# embeddings/embedder.py
from langchain_openai import OpenAIEmbeddings

# 使用 OpenRouter 的 Embedding 模型
embedding_model = OpenAIEmbeddings(
    base_url="https://openrouter.ai/api/v1",
    api_key="你的API_KEY",
    model="text-embedding-3-small"
)

def get_embedding_model():
    return embedding_model
