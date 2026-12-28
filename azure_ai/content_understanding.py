import json
from azure.core.serialization import AzureJSONEncoder
import os
from dotenv import load_dotenv
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.ai.contentunderstanding.models import AnalysisResult, AnalysisInput
from azure.core.credentials import AzureKeyCredential

load_dotenv()

"""
begin_analyze - Files hosted remotely (examples: Azure blob storage, public URLs, etc.)
begin_analyze_binary - Local files on disk or file currently in memory

# Azure AI Content Understanding — Prebuilt `analyzer_id` Reference

In the `azure-ai-contentunderstanding` Python SDK, `client.begin_analyze_binary(analyzer_id=...)` accepts either a **prebuilt analyzer ID** or a **custom analyzer ID**.

---

## 1. Base Analyzers (Foundational)
Used primarily as parent models (`baseAnalyzerId`) when creating custom analyzers, or called directly for raw modality extraction.

| `analyzer_id` | Purpose & Use Case |
| :--- | :--- |
| `prebuilt-document` | Base document processing (extracts text, structure, and layout from PDFs, Office files, and images). |
| `prebuilt-image` | Base image processing (parent for custom visual extraction/classification). |
| `prebuilt-audio` | Base audio processing (transcription and audio feature extraction). |
| `prebuilt-video` | Base video processing (frame, transcript, and visual event extraction). |

---

## 2. Content Extraction Analyzers (OCR & Layout)
Built on top of `prebuilt-document` for text and layout extraction without domain-specific field schemas.

| `analyzer_id` | Purpose & Use Case |
| :--- | :--- |
| `prebuilt-read` | Basic OCR: extracts printed and handwritten text lines, words, and language detection. |
| `prebuilt-layout` | Structural extraction: extracts text, tables, selection marks (checkboxes), paragraphs, titles, and markdown structure. |
| `prebuilt-digitalParse` | Fast parsing for digital-native files (`DOCX`, `XLSX`, `PPTX`, `HTML`, `TXT`, `EML`) without running visual OCR. |

---

## 3. RAG & Search Analyzers (Multimodal)
Optimized for **Retrieval-Augmented Generation (RAG)**, semantic indexing, and knowledge base ingestion.

| `analyzer_id` | Purpose & Use Case |
| :--- | :--- |
| `prebuilt-documentSearch` | Extracts semantic markdown, figures, and summaries from documents for vector search/RAG. |
| `prebuilt-imageSearch` | Generates descriptions and extracts text/context from standalone images for search. |
| `prebuilt-audioSearch` | Transcribes audio, labels speakers, and generates summaries for searchable call/meeting logs. |
| `prebuilt-videoSearch` | Segments video into scenes, extracts transcripts, and summarizes visual events for indexing. |

---

## 4. Domain-Specific Analyzers (Structured Fields)
Preconfigured with domain schemas to extract normalized JSON fields (dates, currency, line items, IDs).

### Procurement & Retail

| `analyzer_id` | Purpose & Use Case |
| :--- | :--- |
| `prebuilt-procurement` | Composed router that automatically classifies and routes procurement files. |
| `prebuilt-invoice` | Customer/vendor details, invoice numbers, dates, totals, and line-item tables. |
| `prebuilt-receipt` | General retail and dining sales receipts (merchant, items, tax, tip, total). |
| `prebuilt-receipt.generic` | Standard retail/POS receipts. |
| `prebuilt-receipt.hotel` | Hotel folios and itemized lodging stays. |
| `prebuilt-purchaseOrder` | Purchase order forms and requested line items. |
| `prebuilt-utilityBill` | Electricity, water, gas, internet, and phone bills. |
| `prebuilt-creditMemo` | Vendor credit memos and adjustments. |

### Identity & Personal Records

| `analyzer_id` | Purpose & Use Case |
| :--- | :--- |
| `prebuilt-idDocument` | Passports, driver's licenses, and national ID cards. |
| `prebuilt-businessCard` | Names, job titles, companies, phone numbers, emails, and addresses. |
| `prebuilt-healthInsuranceCard.us` | US health insurance member IDs, group numbers, and payers. |
| `prebuilt-marriageCertificate.us` | US marriage certificates. |

### Financial, Legal & Banking

| `analyzer_id` | Purpose & Use Case |
| :--- | :--- |
| `prebuilt-contract` | Legal agreements, contracting parties, effective/execution dates, and jurisdictions. |
| `prebuilt-bankStatement` | Account numbers, balances, statement periods, and transaction tables. |
| `prebuilt-bankStatement.us` | US-specific bank statement fields and formatting. |
| `prebuilt-creditCard` | Payment card numbers, cardholder names, expiration dates, and issuing banks. |
| `prebuilt-check.us` | US bank checks (payee, payer, amount, date, MICR line). |
| `prebuilt-payStub.us` | Employee pay stubs, gross/net pay, and deductions. |

### US Tax & US Mortgage

| `analyzer_id` | Purpose & Use Case |
| :--- | :--- |
| `prebuilt-tax.us` | Unified router that classifies and extracts major US tax forms. |
| `prebuilt-tax.us.w2` | US Form W-2 (Wage and Tax Statement). |
| `prebuilt-tax.us.w4` | US Form W-4 (Employee's Withholding Certificate). |
| `prebuilt-tax.us.1040` | US Form 1040 (Individual Income Tax Return). |
| `prebuilt-tax.us.1098` | US Form 1098 (Mortgage Interest Statement & variations). |
| `prebuilt-tax.us.1099` | US Form 1099 (Miscellaneous/NEC/INT/DIV income statements). |
| `prebuilt-tax.us.1095` | US Form 1095 (Health Insurance Marketplace/Employer coverage). |
| `prebuilt-mortgage.us` | Unified router for US mortgage intake packets. |
| `prebuilt-mortgage.us.1003` | Uniform Residential Loan Application (Form 1003). |
| `prebuilt-mortgage.us.1004` | Uniform Residential Appraisal Report (Form 1004). |
| `prebuilt-mortgage.us.1005` | Verification of Employment (Form 1005). |
| `prebuilt-mortgage.us.1008` | Uniform Underwriting and Transmittal Summary (Form 1008). |
| `prebuilt-mortgage.us.closingDisclosure` | Mortgage Closing Disclosure (CD) forms. |


"""

endpoint = os.environ["CONTENT_UNDERSTANDING_ENDPOINT"]
credential = AzureKeyCredential(os.environ["CONTENT_UNDERSTANDING_API_KEY"])

cuc = ContentUnderstandingClient(endpoint=endpoint, credential=credential)
    
# with open("wordpress-pdf-invoice-plugin-sample.pdf", "rb") as file:
#     poller = cuc.begin_analyze_binary(
#         analyzer_id="prebuilt-document",
#         binary_input=file.read(),
#         content_type="application/pdf"
#     )
#     result: AnalysisResult = poller.result()
# print(json.dumps(result.as_dict(), indent=2, cls=AzureJSONEncoder))

poller = cuc.begin_analyze(
    analyzer_id="prebuilt-document",
    inputs=[AnalysisInput(url="https://slicedinvoices.com/pdf/wordpress-pdf-invoice-plugin-sample.pdf")],
)
result: AnalysisResult = poller.result()
print(json.dumps(result.as_dict(), indent=2, cls=AzureJSONEncoder))

# for analyzer in cuc.list_analyzers():
#     print(f"{analyzer.analyzer_id}: {analyzer.description}")