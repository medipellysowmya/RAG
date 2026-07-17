import os
from google import genai

# Gemini API Key
client = genai.Client(api_key="")

CHUNKS_FOLDER = "Chunks"

for page_folder in os.listdir(CHUNKS_FOLDER):

    page_path = os.path.join(CHUNKS_FOLDER, page_folder)

    if os.path.isdir(page_path):

        print(f"\nProcessing Page: {page_folder}")

        for chunk_file in os.listdir(page_path):

            if chunk_file.endswith(".txt"):

                chunk_path = os.path.join(page_path, chunk_file)

                with open(chunk_path, "r", encoding="utf-8") as f:
                    text = f.read()

                response = client.models.embed_content(
                    model="gemini-embedding-001",
                    contents=text
                )

                embedding = response.embeddings[0].values

                print(chunk_file)
                print("Dimensions :", len(embedding))
                print("First 5 Values :", embedding[:5])
                print("-" * 50)