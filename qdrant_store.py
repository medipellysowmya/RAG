from dotenv import dotenv_values
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams

# Read values from .env
config = dotenv_values(".env")

# Connect to Qdrant
client = QdrantClient(
    url=config["QDRANT_URL"],
    api_key=config["QDRANT_API_KEY"]
)

collection_name = "college_documents"

# Get existing collections
collections = client.get_collections().collections

collection_names = [c.name for c in collections]

# Create collection if it doesn't exist
if collection_name not in collection_names:

    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(
            size=3072,
            distance=Distance.COSINE
        )
    )

    print("✅ Collection Created Successfully!")

else:
    print("✅ Collection Already Exists!")