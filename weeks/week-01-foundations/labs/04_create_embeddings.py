
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("API_KEY")
)

deployment_name = "text-embedding-3-small"

text = "Azure AI Foundry is Microsoft's AI platform."

response = client.embeddings.create(
    model=deployment_name,
    input=text
)

embedding = response.data[0].embedding

print("\nInput Text:")
print(text)

print("\nEmbedding Dimension:")
print(len(embedding))

print("\nFirst 10 Values:")
print(embedding[:10])
