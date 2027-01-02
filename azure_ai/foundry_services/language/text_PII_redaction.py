import os
import requests
from dotenv import load_dotenv

load_dotenv()

SUBSCRIPTION_KEY = os.environ.get("AZURE_LANGUAGE_KEY", os.environ.get("CONTENT_UNDERSTANDING_API_KEY", ""))
endpoint = os.environ.get("AZURE_LANGUAGE_ENDPOINT", "https://agentresourcefoundry.cognitiveservices.azure.com/")

path = "/text/analytics/v3.1/entities/recognition/pii"
url = endpoint.rstrip("/") + path

headers = {
    "Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY,
    "Content-Type": "application/json",
}

payload = {
    "documents": [
        {
            "id": "1",
            "language": "en",
            "text": "Hi, I am Alex. My phone is 555-0101 and my SSN is 859-98-0987.",
        }
    ]
}

response = requests.post(url, headers=headers, json=payload, timeout=30)
response.raise_for_status()
result = response.json()

document = result["documents"][0]
print("Original Text:")
print(payload["documents"][0]["text"])
print("\nRedacted Text:")
print(document["redactedText"])
print("\nDetected PII Entities:")
for entity in document.get("entities", []):
    print(f"- {entity.get('category')}: {entity.get('text')}")

""""
Original Text:
Hi, I am Alex. My phone is 555-0101 and my SSN is 859-98-0987.

Redacted Text:
Hi, I am ****. My phone is ******** and my SSN is ***********.

Detected PII Entities:
- Person: Alex
- PhoneNumber: 555-0101
- USSocialSecurityNumber: 859-98-0987
"""