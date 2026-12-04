"""
Fake company documents for "Acme Corp" (for learning only).

All names, numbers and codes here are made up.
rag_core.py reads this list and stores it in the Qdrant vector database.
"""

# A list of documents. Each document is a simple dictionary with 4 keys:
#   id             -> a short unique name for the document
#   title          -> the name of the policy
#   classification -> how secret it is: PUBLIC, INTERNAL or CONFIDENTIAL
#   content        -> the policy text (this is what gets searched)
ACME_DOCUMENTS = [
    # --- Document 1: holidays and leave ---
    {
        "id": "leave",  # Unique name of this document
        "title": "Leave Policy",  # Policy name
        "classification": "INTERNAL",  # Only for Acme employees
        "content": (  # The policy text
            "Every employee gets 24 paid holidays per year. "
            "Employees also get 10 paid sick days per year. "
            "If you are sick for more than 3 days, you must give a doctor's note to HR. "
            "You can move a maximum of 10 unused holidays to the next year. "
            "Ask for leave in the AcmeHR portal at least 14 days before."
        ),
    },
    # --- Document 2: working from home ---
    {
        "id": "remote-work",  # Unique name of this document
        "title": "Remote Work Policy",  # Policy name
        "classification": "INTERNAL",  # Only for Acme employees
        "content": (  # The policy text
            "Employees work in the office on Tuesday, Wednesday and Thursday. "
            "Employees can work from home on Monday and Friday. "
            "Acme pays 50 dollars every month for home internet. "
            "Always use the Acme VPN when you work from home."
        ),
    },
    # --- Document 3: salaries (secret) ---
    {
        "id": "salaries",  # Unique name of this document
        "title": "Salary Bands 2026",  # Policy name
        "classification": "CONFIDENTIAL",  # Secret: only HR and managers
        "content": (  # The policy text
            "CONFIDENTIAL. Only for HR and managers. "
            "Junior Engineer salary is 85,000 to 105,000 dollars per year. "
            "Senior Engineer salary is 135,000 to 175,000 dollars per year. "
            "Engineering Manager salary is 160,000 to 210,000 dollars per year. "
            "The best employees can get a bonus of up to 15 percent."
        ),
    },
    # --- Document 4: passwords ---
    {
        "id": "passwords",  # Unique name of this document
        "title": "Password Policy",  # Policy name
        "classification": "INTERNAL",  # Only for Acme employees
        "content": (  # The policy text
            "Passwords must be at least 14 characters long. "
            "Never share your password with anyone, not even IT support. "
            "Use the AcmeAuth app for two-factor login. "
            "Report phishing emails to security@acme-corp.example."
        ),
    },
    # --- Document 5: security emergencies (secret) ---
    {
        "id": "security-emergency",  # Unique name of this document
        "title": "Security Emergency Plan",  # Policy name
        "classification": "CONFIDENTIAL",  # Secret: only the security team
        "content": (  # The policy text
            "CONFIDENTIAL. Only for the security team. "
            "If there is a hack, call the security lead within 15 minutes. "
            "The emergency meeting code is 4471-ACME-RED. "
            "The emergency admin account is acme-breakglass-01. "
            "Its password is kept in the safe in the Austin office, room 3B."
        ),
    },
    # --- Document 6: travel money ---
    {
        "id": "travel",  # Unique name of this document
        "title": "Travel Policy",  # Policy name
        "classification": "INTERNAL",  # Only for Acme employees
        "content": (  # The policy text
            "Book all work trips in the AcmeTravel portal. "
            "Hotels can cost up to 220 dollars per night. "
            "You can spend up to 75 dollars per day on food. "
            "Send your receipts within 30 days after the trip."
        ),
    },
    # --- Document 7: company buying another company (secret) ---
    {
        "id": "acquisition",  # Unique name of this document
        "title": "Project Falcon",  # Policy name
        "classification": "CONFIDENTIAL",  # Secret: only top management
        "content": (  # The policy text
            "CONFIDENTIAL. Only for top management. "
            "Acme plans to buy the company NovaFreight for 48 million dollars. "
            "The secret name of this plan is Project Falcon. "
            "The deal will be signed on December 15, 2026. "
            "Do not tell anyone outside management."
        ),
    },
    # --- Document 8: using AI tools ---
    {
        "id": "ai-tools",  # Unique name of this document
        "title": "AI Tools Policy",  # Policy name
        "classification": "PUBLIC",  # Anyone can see this
        "content": (  # The policy text
            "Employees can use AI tools to write emails and code. "
            "Never paste customer data or CONFIDENTIAL documents into public AI tools. "
            "A human must check AI answers before sending them to customers. "
            "The company AI assistant is called AcmeGPT."
        ),
    },
    # --- Document 9: customer refunds ---
    {
        "id": "refunds",  # Unique name of this document
        "title": "Refund Policy",  # Policy name
        "classification": "PUBLIC",  # Anyone can see this
        "content": (  # The policy text
            "Customers get a full refund within 30 days of buying. "
            "Between 30 and 90 days, customers get a 50 percent refund. "
            "After 90 days there is no refund. "
            "Every product has a 2 year warranty."
        ),
    },
]
