from dotenv import dotenv_values
from google import genai
from qdrant_client import QdrantClient

# ------------------------------------
# Load Environment Variables
# ------------------------------------

config = dotenv_values(".env")

# Gemini Client
gemini_client = genai.Client(
    api_key=config["GEMINI_API_KEY"]
)

# Qdrant Client
qdrant_client = QdrantClient(
    url=config["QDRANT_URL"],
    api_key=config["QDRANT_API_KEY"]
)

COLLECTION_NAME = "college_documents"

# ------------------------------------
# Get User Question
# ------------------------------------

question = input("Ask your question: ")

# ------------------------------------
# Generate Question Embedding
# ------------------------------------

embedding_response = gemini_client.models.embed_content(
    model="gemini-embedding-001",
    contents=question
)

question_vector = embedding_response.embeddings[0].values

# ------------------------------------
# Search Qdrant
# ------------------------------------

results = qdrant_client.query_points(
    collection_name=COLLECTION_NAME,
    query=question_vector,
    limit=3,
    with_payload=True
).points

# ------------------------------------
# Build Context
# ------------------------------------

context = ""

for point in results:

    context += point.payload["text"]
    context += "\n\n"

# ------------------------------------
# Build Prompt
# ------------------------------------

prompt = f"""
You are an AI assistant for Vasavi IntelliConnect.

Answer ONLY using the context provided below.

If the answer is not available in the context,
reply with:

'I couldn't find that information in the university documents.'

Context:

{context}

Question:

{question}
"""

# ------------------------------------
# Ask Gemini
# ------------------------------------

response = gemini_client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print("\n" + "=" * 60)
print("ANSWER")
print("=" * 60)
print(response.text)