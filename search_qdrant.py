from dotenv import dotenv_values
from google import genai
from qdrant_client import QdrantClient

# -----------------------------
# Load Configuration
# -----------------------------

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

# -----------------------------
# Get User Question
# -----------------------------

question = input("Ask a question: ")

# -----------------------------
# Generate Question Embedding
# -----------------------------

response = gemini_client.models.embed_content(
    model="gemini-embedding-001",
    contents=question
)

question_vector = response.embeddings[0].values

print("\nQuestion embedding generated.")

# -----------------------------
# Search Qdrant
# -----------------------------

results = qdrant_client.query_points(
    collection_name=COLLECTION_NAME,
    query=question_vector,
    limit=3,
    with_payload=True
).points

# -----------------------------
# Display Results
# -----------------------------

print("\nTop Matching Chunks\n")

for i, point in enumerate(results, start=1):

    print("=" * 60)

    print(f"Result {i}")

    print("Similarity Score:", point.score)

    print("Page:", point.payload["page"])

    print("Chunk:", point.payload["chunk"])

    print("\nText:\n")

    print(point.payload["text"])

    print()