import os
import requests
from dotenv import load_dotenv

load_dotenv()

SUBSCRIPTION_KEY = os.environ.get("AZURE_LANGUAGE_KEY", os.environ.get("CONTENT_UNDERSTANDING_API_KEY", ""))
endpoint = os.environ.get("AZURE_LANGUAGE_ENDPOINT", "https://agentresourcefoundry.cognitiveservices.azure.com/")

path = "/language/:analyze-text?api-version=2024-11-15-preview"
url = endpoint.rstrip("/") + path

headers = {
    "Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY,
    "Content-Type": "application/json",
}

input_file = "/Users/gourbera/Core AI/azure_ai/sample-invoice.md"
with open(input_file, "r", encoding="utf-8") as file:
    document_text = file.read()

payload = {
    "kind": "PiiEntityRecognition",
    "parameters": {
        "modelVersion": "latest",
    },
    "analysisInput": {
        "documents": [{"id": "1", "language": "en", "text": document_text}]
    },
}

response = requests.post(url, headers=headers, json=payload, timeout=30)
response.raise_for_status()
result = response.json()
document = result["results"]["documents"][0]
print("Original Text:")
print(document_text[:500])
print("\nRedacted Text:")
print(document["redactedText"][:500])
print("\nDetected PII Entities:")
for entity in document.get("entities", []):
    print(f"- {entity.get('category')}: {entity.get('text')}")