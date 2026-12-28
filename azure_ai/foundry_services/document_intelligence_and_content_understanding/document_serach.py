"""
A sample to demonstrate analyzing with Azure AI Content Understanding Python SDK.

Requirements:
    - Python 3.9 or later

Setup:
    Follow the steps in the URL below to configure your Microsoft Foundry resource and model deployments:
    https://github.com/Azure/azure-sdk-for-python/tree/main/sdk/contentunderstanding/azure-ai-contentunderstanding#configuring-microsoft-foundry-resource

Configuration:
    Before running, update the following variables in the script:
    - AZURE_CONTENT_UNDERSTANDING_ENDPOINT: The endpoint to your Content Understanding resource.
    - CONTENT_UNDERSTANDING_KEY: Your Content Understanding API key (optional if using DefaultAzureCredential).
    - FILE_URL: URL of the file to analyze.

Usage:
    1. Navigate to the directory containing this file:
       # In your terminal
       cd path/to/the/directory/containing/this/file

    2. (Optional) Create and activate a virtual environment:
       python -m venv .venv         # One time setup
       source .venv/bin/activate      # On Linux/macOS
       .venv\\Scripts\\activate        # On Windows

    3. Install dependencies:
       python -m pip install --pre azure-ai-contentunderstanding
       python -m pip install azure-identity

    4. Run the script:
       python sample.py
"""

import json
import os
from urllib.parse import urlparse
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.ai.contentunderstanding.models import AnalysisInput, AnalysisResult
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError
from azure.identity import DefaultAzureCredential
from dotenv import load_dotenv

load_dotenv()

def is_absolute_url(value: str) -> bool:
    parsed_url = urlparse(value)
    return bool(parsed_url.scheme and parsed_url.netloc)


def main() -> None:
    # Insert the following configurations.
    # 1) AZURE_CONTENT_UNDERSTANDING_ENDPOINT - the endpoint to your Content Understanding resource.
    endpoint = "https://agentresourcefoundry.services.ai.azure.com/"

   # 2) CONTENT_UNDERSTANDING_KEY - your Content Understanding API key (optional if using DefaultAzureCredential).
    key = os.environ.get("CONTENT_UNDERSTANDING_API_KEY", "")

    # 3) FILE_URL - you can replace this with your own URL.
    file_url = "https://slicedinvoices.com/pdf/wordpress-pdf-invoice-plugin-sample.pdf"



    # ANALYZER_ID - the ID of the analyzer to use.
    analyzer_id = "prebuilt-documentSearch"

    # API_VERSION - the API version to use.
    api_version = "2026-06-01-preview"

    # Validate Endpoint
    if not is_absolute_url(endpoint):
        print("[Error] Invalid Endpoint. Please provide a valid 'Endpoint'.")
        return

    # Validate File URL
    if not is_absolute_url(file_url):
        print("[Error] Invalid File URL. Please provide a valid URL.")
        return

    # Set up Content Understanding client.
    hasKey = type(key) is str and bool(key.strip()) and "{{CONTENT_UNDERSTANDING_KEY}}" not in key
    credential = AzureKeyCredential(key) if hasKey else DefaultAzureCredential()
    client = ContentUnderstandingClient(endpoint=endpoint, credential=credential, api_version=api_version)

    # [START analyze]
    print(f"Analyzing with {analyzer_id} analyzer...")
    print(f"  File URL: {file_url}\n")

    try:
        poller = client.begin_analyze(
            analyzer_id=analyzer_id,
            inputs=[AnalysisInput(url=file_url)],
        )
        result: AnalysisResult = poller.result()
    except AzureError as err:
        print(f"[Azure Error]: {err.message}")
        return
    except Exception as ex:
        print(f"[Unexpected Error]: {ex}")
        return
    # [END analyze]

    # [START output_result]
    print("=" * 50)
    print("Analysis result:")
    print("=" * 50 + "\n")

    max_display_lines = 50
    result_str = json.dumps(result.as_dict(), indent=2)
    ret_lines = result_str.splitlines()

    if len(ret_lines) > max_display_lines:
        print("\n".join(ret_lines[:max_display_lines]))
        print(f"\n {len(ret_lines) - max_display_lines} more lines to be displayed...\n")
    else:
        print(result_str)
    # [END output_result]


if __name__ == "__main__":
    main()

""""
==================================================
Analysis result:
==================================================

{
  "analyzerId": "prebuilt-documentSearch",
  "apiVersion": "2026-06-01-preview",
  "createdAt": "2026-12-28T06:12:26Z",
  "stringEncoding": "codePoint",
  "warnings": [
    {
      "code": "FigureUnderstandingSkipped",
      "message": "{\"status_code\":400,\"error_code\":\"ResourceError\",\"message\":\"This analyzer needs a 'completion' model deployment for current request, but none was resolved. Either 'models.completion' is not set on the analyzer, or the deployment it references is not registered for this resource. Configure it via 'PATCH /contentunderstanding/defaults'.\"}",
      "target": "models.completion"
    }
  ],
  "contents": [
    {
      "path": "input1",
      "markdown": "<!-- PageHeader: ![SlicedInvoices](figures/1.1) -->\n\n\n# Invoice\n\nFrom:\n[DEMO - Sliced Invoices](http://slicedinvoices.com/demo)\nSuite 5A-1204\n123 Somewhere Street\nYour City AZ 12345\nadmin@slicedinvoices.com\n\n\n<table>\n<tr>\n<td>Invoice Number</td>\n<td>INV-3337</td>\n</tr>\n<tr>\n<td>Order Number</td>\n<td>12345</td>\n</tr>\n<tr>\n<td>Invoice Date</td>\n<td>January 25, 2016</td>\n</tr>\n<tr>\n<td>Due Date</td>\n<td>January 31, 2016</td>\n</tr>\n<tr>\n<td>Total Due</td>\n<td>$93.50</td>\n</tr>\n</table>\n\n\nTo:\nTest Business\n123 Somewhere St\nMelbourne, VIC 3000\ntest@test.com\n\n\n<table>\n<tr>\n<th>Hrs/Qty</th>\n<th>Service</th>\n<th>Rate/Price</th>\n<th>Adjust</th>\n<th>Sub Total</th>\n</tr>\n<tr>\n<td>1.00</td>\n<td>Web Design This is a sample description...</td>\n<td>$85.00</td>\n<td>0.00%</td>\n<td>$85.00</td>\n</tr>\n</table>\n\n\n<table>\n<tr>\n<td>Sub Total</td>\n<td>$85.00</td>\n</tr>\n<tr>\n<td>Tax</td>\n<td>$8.50</td>\n</tr>\n<tr>\n<td>Total</td>\n<td>$93.50</td>\n</tr>\n</table>\n\n\nPa\n\nANZ Bank\nACC # 1234 1234\nBSB # 4321 432\n\n<!-- PageFooter: Payment is due within 30 days from date of invoice. Late payment is subject to fees of 5% per month. Thanks for choosing [DEMO - Sliced Invoices](http://slicedinvoices.com/demo) | [admin@slicedinvoices.com](mailto:admin@slicedinvoices.com) -->\n<!-- PageNumber: Page 1/1 -->\n",
      "kind": "document",
      "startPageNumber": 1,
      "endPageNumber": 1,
      "unit": "inch",
      "pages": [
        {
          "pageNumber": 1,
          "angle": 0,
          "width": 8.2639,
          "height": 11.6806,
          "spans": [
            {
              "offset": 0,
              "length": 1285
            }
          ],
          "words": [
            {
              "content": "SlicedInvoices",
              "span": {
                "offset": 19,
                "length": 14
              },
              "confidence": 0.204,
              "source": "D(1,0.9114,0.3708,2.6854,0.3869,2.6874,0.6755,0.9114,0.6688)"
            },
            {
              "content": "Invoice",
              "span": {
                "offset": 56,
                "length": 7
              },
              "confidence": 0.886,
              "source": "D(1,6.6539,0.7453,7.6788,0.7459,7.6788,1.0117,6.6539,1.0108)"

 2459 more lines to be displayed...
"""