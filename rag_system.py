# ================================================
# UniHelp RAG System - FINAL SMART VERSION
# ================================================

from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader

print("Loading UniHelp Documents...")

# -----------------------------
# LOAD DOCUMENTS
# -----------------------------

documents = {}

files = {
    "registration": "docs/Registration.txt",
    "internship": "docs/Internship.txt",
    "absence": "docs/Absence.txt",
    "certificate": "docs/Certificates.txt"
}

for key, file in files.items():

    try:
        loader = TextLoader(file)
        data = loader.load()

        documents[key] = data[0].page_content

        print("Loaded:", file)

    except:
        print("Missing:", file)

print("Documents Ready")


# -----------------------------
# SMART RETRIEVAL
# -----------------------------

def find_topic(question):

    q = question.lower()

    if any(w in q for w in ["register","registration","inscription"]):
        return "registration"

    elif any(w in q for w in ["internship","stage"]):
        return "internship"

    elif any(w in q for w in ["absence","absent","justification"]):
        return "absence"

    elif any(w in q for w in ["certificate","attestation"]):
        return "certificate"

    else:
        return "unknown"



# -----------------------------
# QUESTION FUNCTION
# -----------------------------

def ask_question(question):

    topic = find_topic(question)

    if topic == "unknown":

        return """
Please ask about:

• Registration
• Internship
• Absence
• Certificates
"""

    context = documents[topic]

    answer = f"""
Answer based on official university documents:

{context}

"""

    return answer