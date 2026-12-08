# Retrieval Strategies

| Retrieval Type | How It Works | Best Suited For |
|---|---|---|
| **Keyword / BM25** | Matches words and terms | Exact terms and identifiers |
| **Dense Vector** | Semantic similarity | Conceptual questions |
| **Hybrid** | Combines keyword and semantic search | Enterprise search |
| **Metadata Filtering** | Filters on attributes | Department, date, classification |
| **Multi-Query** | Generates multiple search queries | Ambiguous or complex questions |
| **HyDE** | Uses a hypothetical answer/document to improve retrieval | Semantic retrieval gaps |
| **Parent-Child** | Retrieves small sections with parent context | Long documents |
| **Multi-Vector** | Represents different document aspects | Multimodal and complex content |
| **Reranking** | Reorders retrieved candidates | Improving relevance |
| **Iterative Retrieval** | Retrieves, reasons, then retrieves again | Multi-step questions |

---

## RAG Architectural Variants

RAG has evolved considerably beyond the original retrieve-then-generate architecture.

| Variant | Architectural Idea | Enterprise Relevance |
|---|---|---|
| **Naive RAG** | Retrieve then generate | Simple knowledge assistants |
| **Advanced RAG** | Improve retrieval, chunking and reranking | Enterprise document search |
| **Modular RAG** | Independent retrieval and generation components | Large enterprise platforms |
| **Hybrid RAG** | Multiple retrieval methods | Heterogeneous enterprise data |
| **Hierarchical RAG** | Multiple levels of document context | Large document collections |
| **Adaptive RAG** | Select retrieval strategies based on query | Different business domains |
| **Corrective RAG** | Evaluate retrieval and correct poor evidence | High-reliability applications |
| **Agentic RAG** | Iterative retrieval and tool use | Complex investigations |
| **GraphRAG** | Graph-enhanced retrieval | Relationship-oriented reasoning |
| **Multimodal RAG** | Retrieve across text, image, audio and video | Engineering and media content |



---

## GraphRAG: A Detailed Example

The GraphRAG approach represents an advanced implementation with several important stages.

### Stage 1: Document Ingestion

Documents are loaded and divided into text units.

### Stage 2: Entity and Relationship Extraction

An LLM identifies entities and relationships from text.

**Example:**

**Document:**
> ABC Components supplies controllers to the Bangalore manufacturing facility.

**Extracted Entities:**
- ABC Components
- Controllers
- Bangalore manufacturing facility

**Extracted Relationships:**
- ABC Components supplies controllers
- Controllers are supplied to Bangalore manufacturing facility

### Stage 3: Graph Construction

Entities and relationships are assembled into a graph structure representing the corpus.

### Stage 4: Community Detection

Related entities are grouped into communities.

**Example Communities:**

**Community 1:**
- Suppliers
- Components
- Manufacturing facilities
- Products

**Community 2:**
- Customers
- Contracts
- Orders
- Revenue relationships

Community detection helps identify groups of closely connected entities and their interactions.

### Stage 5: Community Summarization

The system generates summaries of these communities, providing a higher-level representation of the corpus.

### Stage 6: Query Processing

The system distinguishes two useful retrieval styles:

- **Local Search:** Focuses on specific entities and their relationships.
- **Global Search:** Uses community-level summaries to answer broad questions.

### Stage 7: Answer Synthesis

The LLM synthesizes retrieved information into a coherent response.