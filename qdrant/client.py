# qdrant/client.py
from qdrant_client import QdrantClient

client = QdrantClient(url="http://localhost:6333")

def get_qdrant_client():
    return client
