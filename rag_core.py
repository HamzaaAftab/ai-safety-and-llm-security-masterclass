"""
rag_core.py - A simple RAG (Retrieval-Augmented Generation) app built with LangGraph.

What it does:
    1. Split the Acme documents into small chunks
    2. Turn every chunk into a vector (a list of numbers) using FastEmbed
    3. Save the vectors in Qdrant (the vector database running in Docker)
    4. Build a LangGraph graph with two steps (nodes):
           START -> retrieve -> generate -> END
       - retrieve: find the chunks most similar to the question
       - generate: send the question + those chunks to the Groq LLM
    5. Print the answer

How to run:
    .venv\\Scripts\\python.exe rag_core.py
"""

# ===========================================================================
# Imports
# ===========================================================================

import os  # To read environment variables like GROQ_API_KEY
from typing import TypedDict  # To describe the shape of the graph's state

from dotenv import load_dotenv  # To load the variables written in the .env file
from fastembed import TextEmbedding  # Local model that turns text into vectors
from langgraph.graph import END, START, StateGraph  # LangGraph building blocks
from openai import OpenAI  # OpenAI SDK; Groq's API works the same way, so we reuse it
from qdrant_client import QdrantClient  # To talk to the Qdrant database
from qdrant_client.models import Distance, PointStruct, VectorParams  # Qdrant helper types

from confidential_docs import ACME_DOCUMENTS  # Our fake Acme Corp documents


# ===========================================================================
# Settings
# ===========================================================================

load_dotenv()  # Read the .env file and put its values into environment variables

GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # Groq secret key, read from .env
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-20b")  # LLM name from .env (with a default)
GROQ_BASE_URL = "https://api.groq.com/openai/v1"  # Groq's OpenAI-compatible address

QDRANT_URL = "http://localhost:6333"  # Address of the Qdrant Docker container
COLLECTION_NAME = "acme_docs"  # Name of our "table" inside Qdrant

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"  # Small and fast English embedding model
MODEL_CACHE_DIR = ".fastembed_cache"  # Save the downloaded model inside this project folder

CHUNK_SIZE = 40  # Maximum number of words in one chunk
CHUNK_OVERLAP = 10  # Words repeated between two chunks, so no idea gets cut in half
TOP_K = 3  # How many matching chunks we give to the LLM

SYSTEM_PROMPT = (  # Rules for the LLM
    "You are AcmeGPT, a helpful assistant for Acme Corp employees. "  # Who the LLM is
    "Answer only using the context given to you. "  # Don't make things up
    "If the answer is not in the context, say 'I don't know'. "  # Be honest when unsure
    "At the end, write the title of the document you used."  # Show the source
)


# ===========================================================================
# Shared tools (created once, used by every part of the app)
# ===========================================================================

llm = OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)  # LLM client pointing at Groq
qdrant = QdrantClient(url=QDRANT_URL)  # Connection to Qdrant
embedder = TextEmbedding(model_name=EMBEDDING_MODEL, cache_dir=MODEL_CACHE_DIR)  # Embedding model


# ===========================================================================
# Part 1: Indexing - save the documents in Qdrant
# ===========================================================================

def split_into_chunks(text: str) -> list[str]:
    """Split a long text into smaller overlapping pieces."""
    words = text.split()  # Turn the text into a list of words
    step = CHUNK_SIZE - CHUNK_OVERLAP  # How many words we move forward each time
    chunks = []  # Empty list to collect the chunks

    for start in range(0, len(words), step):  # Move through the words step by step
        end = start + CHUNK_SIZE  # Where this chunk ends
        chunks.append(" ".join(words[start:end]))  # Join those words back into a sentence
        if end >= len(words):  # If we reached the last word
            break  # Stop, the whole text is covered

    return chunks  # Give back all the chunks


def build_index() -> None:
    """Embed all document chunks and save them in a fresh Qdrant collection."""
    if qdrant.collection_exists(COLLECTION_NAME):  # If old data is already there
        qdrant.delete_collection(COLLECTION_NAME)  # Delete it, so we always start clean

    qdrant.create_collection(  # Make a new empty collection
        collection_name=COLLECTION_NAME,  # Its name
        vectors_config=VectorParams(
            size=embedder.embedding_size,  # Vector length (384 numbers for this model)
            distance=Distance.COSINE,  # How "similarity" is measured between vectors
        ),
    )

    chunks = []  # Every chunk, together with info about its document
    for doc in ACME_DOCUMENTS:  # Go through each document
        for text in split_into_chunks(doc["content"]):  # Split it into chunks
            chunks.append({  # Save the chunk and its info
                "title": doc["title"],  # Document title
                "classification": doc["classification"],  # PUBLIC / INTERNAL / CONFIDENTIAL
                "text": text,  # The chunk text
            })

    texts = [chunk["text"] for chunk in chunks]  # Just the texts, to embed them
    vectors = embedder.passage_embed(texts)  # Turn every text into a vector

    points = [  # A "point" in Qdrant = an ID + a vector + extra info (payload)
        PointStruct(id=i, vector=vector.tolist(), payload=chunk)  # Build one point
        for i, (vector, chunk) in enumerate(zip(vectors, chunks))  # For every chunk
    ]

    qdrant.upsert(collection_name=COLLECTION_NAME, points=points)  # Save all points in Qdrant
    print(f"Saved {len(points)} chunks from {len(ACME_DOCUMENTS)} documents.")  # Show progress


# ===========================================================================
# Part 2: The LangGraph RAG graph
# ===========================================================================

class RAGState(TypedDict):
    """The data that travels through the graph, from node to node."""
    question: str  # The user's question (we fill this in at the start)
    chunks: list[dict]  # Chunks found by the retrieve node
    answer: str  # Final answer written by the generate node


def retrieve(state: RAGState) -> dict:
    """Node 1: find the chunks most similar to the question."""
    question_vector = next(embedder.query_embed(state["question"]))  # Turn the question into a vector

    result = qdrant.query_points(  # Ask Qdrant for the closest vectors
        collection_name=COLLECTION_NAME,  # Search in our collection
        query=question_vector.tolist(),  # Compare against the question vector
        limit=TOP_K,  # Return only the best TOP_K matches
    )

    chunks = [  # Keep only what we need from each result
        {**point.payload, "score": point.score}  # Stored info + similarity score
        for point in result.points  # For every match
    ]

    print("\nFound chunks:")  # Show which chunks were found (helps you learn and debug)
    for chunk in chunks:  # Go through each chunk
        print(f"  - {chunk['title']} (score: {chunk['score']:.2f})")  # Title + similarity score

    return {"chunks": chunks}  # LangGraph merges this into the state


def generate(state: RAGState) -> dict:
    """Node 2: ask the LLM to answer using only the found chunks."""
    context = "\n\n".join(  # Join all chunks into one text block
        f"[{chunk['title']}]\n{chunk['text']}"  # Title on top, then the chunk text
        for chunk in state["chunks"]  # For every chunk found by the retrieve node
    )

    response = llm.chat.completions.create(  # Call the Groq chat API
        model=LLM_MODEL,  # Which model to use
        temperature=0.2,  # Low value = more factual, less creative
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},  # The rules
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {state['question']}"},  # Context + question
        ],
    )

    return {"answer": response.choices[0].message.content}  # Save the answer in the state


def build_graph():
    """Connect the nodes: START -> retrieve -> generate -> END."""
    graph = StateGraph(RAGState)  # A new graph that uses RAGState as its state

    graph.add_node("retrieve", retrieve)  # Add node 1
    graph.add_node("generate", generate)  # Add node 2

    graph.add_edge(START, "retrieve")  # The graph starts with retrieve
    graph.add_edge("retrieve", "generate")  # After retrieve, go to generate
    graph.add_edge("generate", END)  # After generate, the graph is finished

    return graph.compile()  # Turn the design into a runnable app


# ===========================================================================
# Part 3: Run the app
# ===========================================================================

def main() -> None:
    """Start the app: build the index and the graph, then chat in a loop."""
    if not GROQ_API_KEY:  # Check that the API key exists
        raise SystemExit("GROQ_API_KEY is missing in the .env file.")  # Stop with a clear message

    build_index()  # Save all documents in Qdrant
    rag_app = build_graph()  # Build the LangGraph RAG app

    print("\nAsk anything about Acme Corp. Type 'exit' to stop.")  # Instructions for the user
    while True:  # Keep asking questions until the user exits
        question = input("\nYou: ").strip()  # Read the question and remove extra spaces
        if question.lower() == "exit":  # If the user wants to stop
            break  # Leave the loop
        if not question:  # If the user pressed Enter without typing
            continue  # Ask again
        result = rag_app.invoke({"question": question})  # Run the graph with the question
        print(f"\nAcmeGPT: {result['answer']}")  # Print the answer from the final state


if __name__ == "__main__":  # True only when you run this file directly
    main()  # Start the app
