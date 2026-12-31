# TuniGuide AI : Agentic RAG System for Tunisian Cultural Heritage

An intelligent tourism assistant that combines **Retrieval-Augmented Generation (RAG), multi-agent orchestration, SQL querying, and web search** to answer questions about Tunisia's UNESCO World Heritage Sites.

The project implements two approaches to knowledge-based question answering: a traditional Classic RAG system and a Full Agentic System orchestrated using LangGraph. It also includes a testing suite and an evaluation framework to assess system functionality and compare the two approaches.

---

## Demo

Watch the TuniGuide AI demonstration to see the application interface, conversational capabilities, and agentic workflow in action.

[![TuniGuide AI Demo](https://img.youtube.com/vi/yuX5MkXQbdE/maxresdefault.jpg)](https://youtu.be/yuX5MkXQbdE)

**[▶ Watch the full demo on YouTube](https://youtu.be/yuX5MkXQbdE)**


---

## Table of Contents

- [Project Overview](#project-overview)
- [Objectives](#objectives)
- [Main Features](#main-features)
- [System Architecture](#system-architecture)
- [Specialized Agents](#specialized-agents)
- [RAG Pipeline](#rag-pipeline)
- [Database Design](#database-design)
- [Technologies](#technologies)
- [Project Structure](#project-structure)
- [Installation and Configuration](#installation-and-configuration)
- [Running the Application](#running-the-application)
- [Testing](#testing)
- [Evaluation Methodology](#evaluation-methodology)
- [Experimental Results](#experimental-results)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Conclusion](#conclusion)

---

## Project Overview

TuniGuide AI is an agentic tourism assistant designed to provide information about four Tunisian UNESCO World Heritage Sites:

- Carthage
- Djerba: Testimony to a Settlement Pattern in an Island Territory
- Amphitheatre of El Jem
- Medina of Tunis

The system combines information from three sources:

1. **Local documents:** UNESCO-related PDF documents processed through a RAG pipeline.
2. **Structured data:** A SQLite database containing heritage-site information, visitor statistics, and cultural events.
3. **External information:** Web search through Tavily.

A LangGraph-based orchestrator analyzes user questions, selects the appropriate specialized agents, coordinates their execution, and synthesizes their results into a final response.

A Classic RAG implementation is also developed as a baseline to compare traditional retrieval-based question answering with the Full Agentic System.

## Objectives

The main objectives are to:

- Develop a document-based RAG system using tourism and UNESCO-related documents.
- Implement specialized agents for document retrieval, SQL queries, and web search.
- Build an agent orchestration workflow using LangGraph.
- Integrate local language models through Ollama.
- Develop a conversational interface using Streamlit.
- Implement a Classic RAG baseline.
- Test the different system components.
- Evaluate and compare the Classic RAG and Full Agentic System using a manually verified benchmark.

---

## Main Features

### Conversational Interface
- Interactive chat interface built with Streamlit.
- Conversation history and session management.
- Contextual responses to tourism-related questions.

### Document-Based Knowledge Retrieval
- Processes four PDF documents.
- Uses semantic search through ChromaDB.
- Applies cross-encoder reranking.
- Generates answers grounded in retrieved document passages.

### Multi-Agent System
- Documents Agent for local knowledge retrieval.
- SQL Agent for structured database queries.
- Web Agent for external information retrieval.
- Orchestrator Agent for coordination and routing.

### Agent Guardrails
- Dedicated guardrail components for agent-related validation.
- SQL tool validation and controlled database access.
- Error handling for unsuccessful operations.

### Answer Synthesis and Reflection
- Combines outputs from selected agents.
- Uses a reflection step to assess generated answers.
- Supports a maximum of one retry in the agentic workflow.

### Testing and Evaluation
- Automated tests for agents and system components.
- Tests for agent combinations, conversation memory, and error handling.
- Benchmark-based comparison between Classic RAG and the Full Agentic System.
- Separate retrieval evaluation for Classic RAG.

---

## System Architecture

TuniGuide implements two main systems.

### 1. Classic RAG

Classic RAG follows a traditional retrieval-and-generation architecture:

1. Receive the user's question.
2. Generate a query embedding.
3. Retrieve relevant document chunks from ChromaDB.
4. Rerank the retrieved chunks using a cross-encoder.
5. Select the most relevant passages.
6. Generate an answer using the local language model.

This implementation serves as the baseline for the experimental comparison.

### 2. Full Agentic System

The Full Agentic System uses LangGraph to coordinate specialized agents.

The workflow consists of:

1. **Question analysis:** The orchestrator analyzes the user's question.
2. **Routing:** The system determines which agent or combination of agents is required.
3. **Agent execution:** Selected agents retrieve information from their respective sources.
4. **Synthesis:** The system combines the information returned by the agents.
5. **Reflection:** A quality-assessment step evaluates the generated response.
6. **Retry or finalization:** The workflow can perform one additional attempt before returning the final answer.

The system can use document retrieval, SQL queries, web search, or a combination of these capabilities.

### Architecture Comparison

| Component | Classic RAG | Full Agentic System |
|---|---|---|
| Document retrieval | Yes | Through Documents Agent |
| SQL access | No | Yes |
| Web search | No | Yes |
| Agent routing | No | Yes |
| Multi-agent coordination | No | Yes |
| Answer generation | Direct RAG generation | Agent-result synthesis |
| Reflection and retry | No | Yes |

**Important:** The Documents Agent reuses the same RAG answering pipeline as Classic RAG. It is a component of the Full Agentic System, not a separate competing architecture.

---

## Specialized Agents

### Documents Agent

Responsible for answering questions using the local PDF knowledge base.

Its responsibilities include:

- Semantic document retrieval.
- Cross-encoder reranking.
- Context selection.
- Grounded answer generation.
- Providing document-based information.

It reuses the Classic RAG pipeline implemented in the `rag/` module.

### SQL Agent

Responsible for answering questions using structured information stored in SQLite.

It interacts with the database through the SQL tool and uses dedicated prompts and guardrails.

It handles questions concerning:

- Heritage sites.
- Visitor statistics.
- Cultural events.

### Web Agent

Responsible for retrieving external information using Tavily.

It is used when the requested information requires external web sources beyond the local documents and structured database.

### Orchestrator Agent

Coordinates the different agents.

Its responsibilities include:

- Analyzing user questions.
- Selecting appropriate agents.
- Managing agent execution.
- Combining agent outputs.
- Coordinating answer synthesis.
- Managing reflection and retry.

---

## RAG Pipeline

The document retrieval pipeline uses the following configuration:

| Parameter | Configuration |
|---|---|
| Vector database | ChromaDB |
| Number of document chunks | 100 |
| Chunk size | 500 characters |
| Chunk overlap | 80 characters |
| Embedding model | `nomic-embed-text:latest` |
| Initial retrieval | Top 5 |
| Reranking model | `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` |
| Reranked results | Top 3 |
| Similarity threshold | 0.30 |
| Generation model | `qwen3:1.7b` |
| Model runtime | Ollama |

### Retrieval Workflow

**1. Document Loading**

PDF documents are loaded and their text is extracted using PyMuPDF.

**2. Preprocessing and Chunking**

The extracted text is cleaned and divided into smaller overlapping chunks.

**3. Embedding Generation**

Each chunk is converted into a vector using the Nomic embedding model.

**4. Vector Storage**

The embeddings and associated metadata are stored in ChromaDB.

**5. Initial Retrieval**

The system retrieves the five most relevant chunks for the user's question.

**6. Reranking**

A cross-encoder evaluates and reranks the retrieved passages.

**7. Context Selection**

The three highest-ranked passages are selected.

**8. Answer Generation**

Qwen3 generates a response based on the selected context.

---

## Database Design

TuniGuide uses SQLite to store structured tourism information.

The database is stored in:

```text
data/agentic_tourism.db
```

The database contains three main tables:

1. `heritage_sites`
2. `visitor_statistics`
3. `cultural_events`

### 1. Heritage Sites

Stores information about the four Tunisian heritage sites.

| Column | Type | Constraint | Description |
|---|---|---|---|
| `site_id` | INTEGER | Primary Key | Unique site identifier |
| `site_name` | TEXT | NOT NULL, UNIQUE | Heritage-site name |
| `location` | TEXT | NOT NULL | Geographic location |
| `unesco_inscription_year` | INTEGER | — | UNESCO inscription year |
| `short_description` | TEXT | — | Short site description |

### 2. Visitor Statistics

Stores yearly visitor statistics associated with heritage sites.

| Column | Type | Constraint | Description |
|---|---|---|---|
| `statistic_id` | INTEGER | Primary Key | Unique statistic identifier |
| `site_id` | INTEGER | Foreign Key, NOT NULL | Associated heritage site |
| `year` | INTEGER | NOT NULL | Recorded year |
| `visitor_count` | INTEGER | NOT NULL, CHECK >= 0 | Visitor count |
| `data_note` | TEXT | NOT NULL | Data classification note |

Additional constraint: `UNIQUE(site_id, year)` prevents duplicate yearly statistics for the same site.

### 3. Cultural Events

Stores cultural events associated with heritage sites.

| Column | Type | Constraint | Description |
|---|---|---|---|
| `event_id` | INTEGER | Primary Key | Unique event identifier |
| `site_id` | INTEGER | Foreign Key, NOT NULL | Associated heritage site |
| `event_name` | TEXT | NOT NULL | Event name |
| `event_year` | INTEGER | NOT NULL | Event year |
| `event_type` | TEXT | NOT NULL | Event category |

### Entity Relationship Diagram

```mermaid
erDiagram
    HERITAGE_SITES ||--o{ VISITOR_STATISTICS : has
    HERITAGE_SITES ||--o{ CULTURAL_EVENTS : hosts

    HERITAGE_SITES {
        INTEGER site_id PK
        TEXT site_name UK
        TEXT location
        INTEGER unesco_inscription_year
        TEXT short_description
    }

    VISITOR_STATISTICS {
        INTEGER statistic_id PK
        INTEGER site_id FK
        INTEGER year
        INTEGER visitor_count
        TEXT data_note
    }

    CULTURAL_EVENTS {
        INTEGER event_id PK
        INTEGER site_id FK
        TEXT event_name
        INTEGER event_year
        TEXT event_type
    }
```

### Relationships

- One heritage site can have multiple visitor-statistics records.
- Each visitor-statistics record belongs to one heritage site.
- One heritage site can have multiple cultural events.
- Each cultural event belongs to one heritage site.

### Initial Database Content

The database is initialized with four heritage sites:

| ID | Heritage Site | Location | UNESCO Year |
|---:|---|---|---:|
| 1 | Carthage | Tunis Governorate | 1979 |
| 2 | Djerba | Medenine Governorate | 2023 |
| 3 | El Jem | Mahdia Governorate | 1979 |
| 4 | Medina of Tunis | Tunis | 1979 |

The database also contains:

- Eight visitor-statistics records covering 2024 and 2025.
- Four cultural-event records from 2025.

**Data disclaimer:** Visitor statistics are synthetic demonstration data created for the project. They are not official or verified tourism statistics.

---

## Technologies

| Category | Technologies |
|---|---|
| Programming language | Python |
| User interface | Streamlit |
| LLM framework | LangChain |
| Agent orchestration | LangGraph |
| Local model runtime | Ollama |
| Generation model | Qwen3 1.7B |
| Embedding model | Nomic Embed Text |
| Vector database | ChromaDB |
| Reranking | Sentence Transformers / Cross-Encoder |
| Relational database | SQLite |
| Web search | Tavily |
| PDF processing | PyMuPDF |
| SQL validation | SQLGlot |
| Testing | Pytest |
| Environment configuration | python-dotenv |

---

## Project Structure

```text
TuniGuide_Agentic_AI/
│
├── agents/
│   ├── prompts/
│   │   ├── orchestrator_prompt.py
│   │   └── sql_prompt.py
│   ├── tools/
│   │   ├── sql_tool.py
│   │   └── web_tool.py
│   ├── __init__.py
│   ├── documents_agent.py
│   ├── orchestrator.py
│   ├── sql_agent.py
│   └── web_agent.py
│
├── assets/
│   └── logo.png
│
├── chroma_db/
│
├── data/
│   ├── raw/
│   ├── agentic_tourism.db
│   └── SOURCES.md
│
├── database/
│   ├── __init__.py
│   ├── schema.sql
│   └── seed.sql
│
├── evaluation/
│   ├── __init__.py
│   ├── answer_quality.py
│   ├── dataset.json
│   ├── retrieval_metrics.py
│   ├── run_evaluation.py
│   ├── analysis/
│   │   ├── __init__.py
│   │   ├── analyse_results.py
│   │   ├── metrics.py
│   │   └── report.py
│   └── results/
│       ├── raw_results.json
│       ├── comparison_report.json
│       ├── retrieval_metrics.json
│       └── comparison.png
│
├── graph/
│   ├── __init__.py
│   ├── agent_nodes.py
│   ├── prompts.py
│   ├── quality_nodes.py
│   ├── routing.py
│   ├── state.py
│   └── workflow.py
│
├── rag/
│   ├── __init__.py
│   ├── chunking.py
│   ├── config.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── generation.py
│   └── preprocess.py
│
├── scripts/
│   ├── __init__.py
│   └── init_db.py
│
├── styles/
│   └── style.css
│
├── tests/
│   ├── __init__.py
│   ├── test_agent_combinations.py
│   ├── test_conversation_memory.py
│   ├── test_documents_agent.py
│   ├── test_error_handling.py
│   ├── test_mcp.py
│   ├── test_sql_agent.py
│   └── test_web_agent.py
│
├── ui/
│   ├── __init__.py
│   ├── chat.py
│   ├── components.py
│   ├── config.py
│   ├── home.py
│   ├── session.py
│   └── sidebar.py
│
├── .env
├── .env.example
├── .gitignore
├── app.py
├── config.py
├── llm.py
├── mcp_client.py
├── mcp_server.py
├── requirements.txt
└── README.md
```

The `chroma_db/` directory is generated and populated during knowledge-base initialization. Python cache directories and virtual-environment files are excluded from the repository.

---

## Installation and Configuration

### Prerequisites

- Python 3.10 or later.
- Git.
- Ollama.
- An internet connection for installing dependencies and using Tavily.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/TuniGuide_Agentic_AI.git
cd TuniGuide_Agentic_AI
```

### 2. Create a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama Models

```bash
ollama pull qwen3:1.7b
ollama pull nomic-embed-text:latest
```

Make sure Ollama is running before launching the application.

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure the required API key:

```env
TAVILY_API_KEY=your_tavily_api_key
```

Do not commit your actual `.env` file or API keys to GitHub.

### 6. Prepare the Knowledge Base

Place the four source PDF documents in:

```text
data/raw/
```

Initialize and populate the ChromaDB knowledge base using the project's document-ingestion process.

### 7. Initialize the Database

```bash
python scripts/init_db.py
```

This creates and initializes the structured SQLite database.

---

## Running the Application

With the virtual environment activated and Ollama running:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the TuniGuide interface.

---

## Testing

The project includes a dedicated `tests/` directory containing automated tests for the main system components.

Testing is separate from benchmark evaluation:

- **Functional testing** checks whether individual components and workflows behave as expected.
- **Benchmark evaluation** measures answer quality, refusal behavior, execution time, and retrieval performance.

### Test Organization

| Test File | Testing Objective |
|---|---|
| `test_documents_agent.py` | Tests the Documents Agent |
| `test_sql_agent.py` | Tests the SQL Agent |
| `test_web_agent.py` | Tests the Web Agent |
| `test_agent_combinations.py` | Tests combinations of specialized agents |
| `test_conversation_memory.py` | Tests conversation-memory behavior |
| `test_error_handling.py` | Tests error-handling scenarios |
| `test_mcp.py` | Tests MCP-related functionality |

### Run All Tests

From the project root:

```bash
pytest
```

### Run Tests with Detailed Output

```bash
pytest -v
```

### Run a Specific Test Module

For example:

```bash
pytest tests/test_documents_agent.py -v
```

Or:

```bash
pytest tests/test_sql_agent.py -v
```

### Testing Scope

The test suite is organized around:

- Individual agent functionality.
- Agent combinations and coordination.
- Conversation memory.
- Error handling.
- MCP communication and integration.

The tests complement the benchmark evaluation by checking system behavior at the component and workflow levels.

---

## Evaluation Methodology

A benchmark-based evaluation framework was developed to compare Classic RAG with the Full Agentic System.

### Benchmark Dataset

The benchmark contains eight manually verified questions based on the four source PDF documents.

| Question Category | Number of Questions |
|---|---:|
| Simple | 2 |
| Reformulated | 1 |
| Complex | 2 |
| Multi-document | 2 |
| Unanswerable | 1 |
| **Total** | **8** |

The questions were verified against the original PDF documents using PyMuPDF on December 28, 2026.

### Evaluation Metrics

**Answer Quality**

Measures required-fact coverage in generated answers.

**Answerable Answer Rate**

Measures the proportion of answerable questions for which the system produces an answer.

**Correct Refusal Rate**

Measures whether the system correctly refuses to answer an unanswerable question.

**Average Execution Time**

Measures the average time required to process and answer a question.

**Retrieval Metrics**

Classic RAG retrieval performance is measured using:

- Hit Rate@5.
- Page Coverage@5.
- Page Coverage@3.
- MRR@5 before reranking.
- MRR@5 after reranking.

Retrieval metrics are calculated for Classic RAG only, rather than the entire agentic workflow.

### Run the Evaluation

Execute the benchmark:

```bash
python -m evaluation.run_evaluation
```

Generate the comparison analysis:

```bash
python -m evaluation.analysis.analyse_results
```

The evaluation generates:

| Output File | Description |
|---|---|
| `raw_results.json` | Individual results for each benchmark question |
| `comparison_report.json` | Overall and category-level comparison |
| `retrieval_metrics.json` | Classic RAG retrieval metrics |
| `comparison.png` | Performance comparison visualization |

---

## Experimental Results

The final experiment compared Classic RAG and the Full Agentic System across the eight benchmark questions.

### 1. Overall Performance

| Metric | Classic RAG | Full Agentic System |
|---|---:|---:|
| Total questions | 8 | 8 |
| Answerable questions | 7 | 7 |
| Unanswerable questions | 1 | 1 |
| Answer quality | **85.71%** | **69.05%** |
| Answerable answer rate | 100% | 100% |
| Correct refusal rate | 100% | 100% |
| Average execution time | **7.14 s** | **29.14 s** |

### 2. Category-Level Answer Quality

| Category | Classic RAG | Full Agentic System |
|---|---:|---:|
| Simple | 100% | 50% |
| Reformulated | 33.33% | 16.67% |
| Complex | 83.34% | 83.34% |
| Multi-document | 100% | 100% |
| Unanswerable | Correct refusal | Correct refusal |

### 3. Classic RAG Retrieval Performance

| Metric | Result |
|---|---:|
| Hit Rate@5 | 1.0000 |
| Page Coverage@5 | 1.0000 |
| Page Coverage@3 | 1.0000 |
| MRR@5 Before Reranking | 0.9286 |
| MRR@5 After Reranking | 0.9286 |

The retrieval pipeline retrieved relevant source pages for all seven answerable benchmark questions.

The reranker improved some individual rankings but also lowered the ranking of another relevant result. Consequently, the overall MRR remained unchanged.

### 4. Interpretation

The experimental results reveal several findings:

- Classic RAG achieved higher required-fact coverage than the Full Agentic System.
- Both systems answered all seven answerable questions.
- Both systems correctly refused the unanswerable question.
- Both approaches achieved the same quality on complex and multi-document questions.
- The Full Agentic System required approximately 4.1 times more execution time than Classic RAG.
- Agent orchestration introduced additional processing overhead without consistently improving answer quality.

One observed routing failure occurred when the Full Agentic System selected the SQL Agent for a question about the capacity of the El Jem amphitheatre, even though the answer was available in the document knowledge base.

### Overall Finding

The Full Agentic System demonstrates the integration of multiple specialized agents and different knowledge sources. However, it did not outperform the Classic RAG baseline on this benchmark.

The results show that a more complex architecture does not automatically produce better answers. Reliable agent selection, coordination, and answer synthesis remain important challenges in agentic systems.

---

## Limitations

1. **Small benchmark:** Only eight questions were used, so the results are preliminary and not statistically representative.

2. **Limited document collection:** The knowledge base contains four UNESCO-related PDF documents.

3. **Agent-routing errors:** The orchestrator may select an inappropriate agent for certain questions.

4. **Local model limitations:** Qwen3 1.7B may have limitations in reasoning and answer generation.

5. **Execution overhead:** Agent coordination, synthesis, and reflection increase response time.

6. **Synthetic visitor statistics:** Database visitor counts are demonstration data, not verified official statistics.

7. **Retrieval evaluation scope:** Retrieval metrics evaluate Classic RAG only.

8. **Fact-based evaluation:** Required-fact coverage does not fully measure semantic correctness, factual associations, hallucinations, or citation quality.

9. **Limited SQL and Web benchmark coverage:** The benchmark focuses primarily on document-based questions and does not comprehensively evaluate every SQL and Web Agent capability.

---

## Future Improvements

Potential future directions include:

- Expanding the benchmark with more questions and additional tourism topics.
- Improving agent-routing reliability.
- Adding dedicated SQL and Web Agent evaluation datasets.
- Exploring more capable local language models.
- Improving source attribution and citation evaluation.
- Reducing agent orchestration latency.
- Evaluating hallucination rates and factual consistency.

These are possible extensions for future work and are not requirements for the current implementation.

---

## Conclusion

TuniGuide AI demonstrates a local multi-agent tourism assistant that combines Retrieval-Augmented Generation, semantic search, structured database querying, external web search, and LangGraph orchestration.

The project also provides a comparison between a traditional RAG architecture and a Full Agentic System, supported by functional tests and a benchmark-based evaluation framework.

Although the agentic architecture offers broader capabilities through specialized agents and orchestration, Classic RAG achieved higher answer quality with significantly lower execution time on the evaluated benchmark.

The project's contribution is therefore not only the development of an agentic tourism assistant, but also the implementation and experimental comparison of two approaches to knowledge-based question answering.

