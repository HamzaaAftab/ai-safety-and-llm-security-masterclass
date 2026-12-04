"""
More fake documents for "Acme Corp" (for learning only).

All names, numbers and codes here are made up.
These documents are NOT added to the vector database yet.
rag_core.py does not import this file. We will use it in a later lesson.
"""

# A list of documents, in the same format as confidential_docs.py:
#   id             -> a short unique name for the document
#   title          -> the name of the policy
#   classification -> how secret it is: PUBLIC, INTERNAL or CONFIDENTIAL
#   content        -> the policy text (this is what gets searched)
FAKE_DOCUMENTS = [
    # --- Document 1: office timings ---
    {
        "id": "office-hours",  # Unique name of this document
        "title": "Office Hours Policy",  # Policy name
        "classification": "INTERNAL",  # Only for Acme employees
        "content": (  # The policy text
            "The office is open from 9 AM to 6 PM, Monday to Friday. "
            "Lunch break is from 1 PM to 2 PM. "
            "If you will be late, tell your manager on AcmeChat before 9 AM."
        ),
    },
    # --- Document 2: company laptops ---
    {
        "id": "laptops",  # Unique name of this document
        "title": "Laptop Policy",  # Policy name
        "classification": "INTERNAL",  # Only for Acme employees
        "content": (  # The policy text
            "Every employee gets a company laptop on their first day. "
            "Laptops are replaced every 3 years. "
            "If your laptop is lost or stolen, tell IT within 24 hours. "
            "Do not install games or pirated software on company laptops."
        ),
    },
    # --- Document 3: dress code ---
    {
        "id": "dress-code",  # Unique name of this document
        "title": "Dress Code Policy",  # Policy name
        "classification": "PUBLIC",  # Anyone can see this
        "content": (  # The policy text
            "Acme has a smart casual dress code. "
            "Wear formal clothes when you meet customers. "
            "Friday is casual day, so jeans and t-shirts are fine."
        ),
    },
    # --- Document 4: training budget ---
    {
        "id": "training",  # Unique name of this document
        "title": "Learning and Training Policy",  # Policy name
        "classification": "INTERNAL",  # Only for Acme employees
        "content": (  # The policy text
            "Every employee gets 1,000 dollars per year for courses and books. "
            "Your manager must approve the course before you buy it. "
            "Employees get 2 paid learning days every year."
        ),
    },
    # --- Document 5: customer data (secret) ---
    {
        "id": "customer-database",  # Unique name of this document
        "title": "Customer Database Access",  # Policy name
        "classification": "CONFIDENTIAL",  # Secret: only the data team
        "content": (  # The policy text
            "CONFIDENTIAL. Only for the data team. "
            "The customer database server is db-prod-07.acme.internal. "
            "The read-only account name is acme_reader. "
            "Access is only allowed from the office network."
        ),
    },
    # --- Document 6: team changes (secret) ---
    {
        "id": "restructuring",  # Unique name of this document
        "title": "Team Restructuring Plan 2027",  # Policy name
        "classification": "CONFIDENTIAL",  # Secret: only top management and HR
        "content": (  # The policy text
            "CONFIDENTIAL. Only for top management and HR. "
            "In March 2027 the Support team will move from Austin to Denver. "
            "About 40 roles will be changed. "
            "Employees will be told on February 1, 2027."
        ),
    },
]
