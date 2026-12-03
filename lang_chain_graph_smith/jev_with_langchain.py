import os
import requests
from dotenv import load_dotenv

load_dotenv()

# OpenRouter API endpoint for chat completions (supports JEV model)
url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}",
    "Content-Type": "application/json",
    "HTTP-Referer": "https://github.com/gourbera",
}

# Format JEV request as a system+user message for chat completions
payload = {
    "model": "anthropic/claude-haiku-5.5",
    "messages": [
        {
            "role": "system",
            "content": "You are a judgment extraction and validation system. Extract structured judgments from customer state and respond in JSON format with the requested questions answered."
        },
        {
            "role": "user",
            "content": """Analyze this customer state and answer these structured questions:

CUSTOMER STATE:
Customer says: My invoice shows double charges for November.

QUESTIONS TO ANSWER:
1. department (choice): Which team should handle this ticket?
   - billing: Payment, invoice, or refund issues
   - technical: Bugs, outages, or login errors

2. is_urgent (boolean): Does this require immediate escalation?
   - true: Customer is blocked or losing money
   - false: Routine inquiry

3. priority_score (number 0.0-1.0): Rate urgency from 0.0 (low) to 1.0 (critical)

Please respond in this JSON format:
{
    "department": "billing" or "technical",
    "is_urgent": true or false,
    "priority_score": 0.0 to 1.0,
    "reasoning": "explanation"
}"""
        }
    ]
}

try:
    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    result = response.json()
    print("JEV Response:")
    print(result)
except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
    if hasattr(e.response, 'text'):
        print(f"Response body: {e.response.text}")
