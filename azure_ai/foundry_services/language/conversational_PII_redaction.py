import os
import requests
from dotenv import load_dotenv

load_dotenv()

SUBSCRIPTION_KEY = os.environ.get("AZURE_LANGUAGE_KEY", os.environ.get("CONTENT_UNDERSTANDING_API_KEY", ""))
endpoint = os.environ.get("AZURE_LANGUAGE_ENDPOINT", "https://agentresourcefoundry.cognitiveservices.azure.com/")

path = "/language/analyze-conversations/jobs?api-version=2024-05-01"
url = endpoint.rstrip("/") + path

headers = {
    "Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY,
    "Content-Type": "application/json",
}

payload = {
    "displayName": "conversational-pii-redaction",
    "analysisInput": {
        "conversations": [
            {
                "id": "conversation1",
                "language": "en",
                "modality": "text",
                "conversationItems": [
                    {
                        "id": "1",
                        "participantId": "Agent",
                        "text": "Hello John, can you confirm your phone number 555-0101?",
                    },
                    {
                        "id": "2",
                        "participantId": "Customer",
                        "text": "Sure, and my email is john.doe@example.com and SSN is 859-98-0987.",
                    },
                    {
                        "id": "3",
                        "participantId": "Agent",
                        "text": "Thanks John. I have your address as 123 Somewhere Street.",
                    },
                ],
            }
        ]
    },
    "tasks": [
        {
            "kind": "ConversationalPIITask",
            "parameters": {
                "modelVersion": "latest",
                "redactionSource": "text",
            },
        }
    ],
}

response = requests.post(url, headers=headers, json=payload, timeout=30)
response.raise_for_status()

operation_url = response.headers["operation-location"]
job_response = requests.get(operation_url, headers=headers, timeout=30)
job_response.raise_for_status()
result = job_response.json()

while result.get("status") in {"notStarted", "running"}:
    job_response = requests.get(operation_url, headers=headers, timeout=30)
    job_response.raise_for_status()
    result = job_response.json()

print("Redacted Conversation:")
task_result = result["tasks"]["items"][0]["results"]["conversations"][0]
for item in task_result.get("conversationItems", []):
    redacted = item.get("redactedContent", {}).get("text", "")
    print(f"Item {item.get('id')}: {redacted}")

print("\nDetected PII Entities:")
for item in task_result.get("conversationItems", []):
    for entity in item.get("entities", []):
        print(f"- {entity.get('category')}: {entity.get('text')}")