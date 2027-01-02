import requests
import os
from dotenv import load_dotenv

load_dotenv()

SUBSCRIPTION_KEY = os.environ.get('CONTENT_UNDERSTANDING_API_KEY', '')

#Construct URL
endpoint = "https://agentresourcefoundry.cognitiveservices.azure.com/"
path = "/translator/document:translate"
url = endpoint + path

headers = {
    "Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY,
}

# Define the parameters 
# Get list of supported languages and code here: https://aka.ms/TranslatorLanguageCodes 
params = {
    "sourceLanguage": "en",
    "targetLanguage": "fr",
    "api-version": "2024-05-01"
}

# Include full path, file name and extension
input_file = "/Users/gourbera/Core AI/azure_ai/sample-invoice.md"
output_file = "/Users/gourbera/Core AI/azure_ai/sample-invoice-fr.md"

# Open the input file in binary mode
with open(input_file, "rb") as document:
    # Define the data to be sent
    # Find list of supported content types here: https://aka.ms/dtsync-content-type
    data = {
        "document": (os.path.basename(input_file), document, "text/plain")
    }

    print(data)

    # Send the POST request
    response = requests.post(url, headers=headers, files=data, params=params)

# # Write the response content to a file
# with open(output_file, "wb") as output_document:
#     output_document.write(response.content)

print(response.content)