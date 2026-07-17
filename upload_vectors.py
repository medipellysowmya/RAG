import os
from dotenv import dotenv_values
from google import genai
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct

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

CHUNKS_FOLDER = "Chunks"

all_chunks = []
metadata = []

# -------------------------
# Read all chunks
# -------------------------

for page_folder in os.listdir(CHUNKS_FOLDER):

    page_path = os.path.join(CHUNKS_FOLDER, page_folder)

    if os.path.isdir(page_path):

        for chunk_file in sorted(os.listdir(page_path)):

            if chunk_file.endswith(".txt"):

                chunk_path = os.path.join(page_path, chunk_file)

                with open(chunk_path, "r", encoding="utf-8") as f:

                    text = f.read()

                all_chunks.append(text)

                metadata.append({
                    "page": page_folder,
                    "chunk": chunk_file,
                    "text": text
                })

print(f"Loaded {len(all_chunks)} chunks")

# -------------------------
# Generate Batch Embeddings
# -------------------------

response = gemini_client.models.embed_content(
    model="gemini-embedding-001",
    contents=all_chunks
)

embeddings = response.embeddings

print(f"Generated {len(embeddings)} embeddings")

# -------------------------
# Convert to Qdrant Points
# -------------------------

points = []

for idx, (embedding, meta) in enumerate(zip(embeddings, metadata), start=1):

    points.append(

        PointStruct(
            id=idx,

            vector=embedding.values,

            payload={
                "page": meta["page"],
                "chunk": meta["chunk"],
                "text": meta["text"]
            }

        )

    )

print(f"Prepared {len(points)} points")

# -------------------------
# Upload to Qdrant
# -------------------------
print("Uploading to collection:", COLLECTION_NAME)
print("Total points:", len(points))

qdrant_client.upsert(
    collection_name=COLLECTION_NAME,
    points=points
)

print("All vectors uploaded successfully!")