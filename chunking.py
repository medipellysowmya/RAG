import os
from google import genai

# Initialize Gemini Client
client = genai.Client(api_key="")

CHUNKS_FOLDER = "Chunks"

all_chunks = []
metadata = []

# Read every chunk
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
                    "chunk": chunk_file
                })

print(f"Total Chunks : {len(all_chunks)}")


# -----------------------------
# Generate Batch Embeddings
# -----------------------------

response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=all_chunks
)

embeddings = response.embeddings

print(f"Embeddings Generated : {len(embeddings)}")

# Display Results

for meta, embedding in zip(metadata, embeddings):

    print("-" * 60)

    print("Page :", meta["page"])

    print("Chunk :", meta["chunk"])

    print("Dimension :", len(embedding.values))

    print("First 5 Values :", embedding.values[:5])