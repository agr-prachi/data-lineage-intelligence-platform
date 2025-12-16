# Data Lineage Intelligence Platform (DLIP)

## Overview
DLIP is an **AI-first data engineering capstone** that deterministically extracts **column-level SQL lineage** and builds **impact analysis** using graph-based techniques. AI/LLMs are intentionally scoped to an **explanation and reasoning layer only**, ensuring correctness, transparency, and explainability.

The platform is designed to mirror real-world enterprise data lineage systems while remaining lightweight and inspectable.

---

## Core Principles
- **Deterministic first**: SQL parsing and lineage are rule-based, not probabilistic
- **AI as an explainer, not a generator**: LLMs explain lineage; they do not infer it
- **Column-level accuracy**: Focus on real impact analysis, not table-only lineage
- **Explainability by design**: Every relationship is traceable and inspectable

---

## What the MVP Does
- Parses SQL queries and extracts column-level lineage
- Builds a directed lineage graph
- Supports upstream and downstream impact analysis
- Uses AI to generate human-readable explanations of lineage paths
- Visualizes lineage and impact in a simple UI

---

## Architecture (High Level)
```
SQL Files
   ↓
SQL Parser (sqlglot)
   ↓
Column Lineage Extractor
   ↓
Graph Builder (NetworkX)
   ↓
Impact Analysis Engine
   ↓
AI Explanation Layer (LLM)
   ↓
UI (Streamlit)
```

---

## Tech Stack
| Layer | Technology |
|-----|-----------|
| Language | Python |
| SQL Parsing | sqlglot |
| Graph Processing | NetworkX |
| Embeddings (optional) | sentence-transformers |
| LLM Access | OpenRouter |
| UI | Streamlit |

---

## Project Structure
```
mvp-data-lineage/
├── main.py
├── parser/
│   ├── sql_parser.py
│   ├── lineage_builder.py
│   └── models.py
├── impact/
│   └── impact_analyzer.py
├── ai/
│   └── explainer.py
├── ui/
│   └── app.py
├── examples/
│   └── sample_queries.sql
├── requirements.txt
└── README.md
```

---

## How to Run the MVP

### 1. Clone the Repository
```
git clone <repo-url>
cd mvp-data-lineage
```

### 2. Create Virtual Environment
```
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate # macOS/Linux
```

### 3. Install Dependencies
```
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file or export variables directly:
```
OPENROUTER_API_KEY=your_api_key_here
```

### 5. Run Lineage via CLI
```
python main.py
```

### 6. Run the UI
```
streamlit run ui/app.py
```

---

## Example Use Case
- A column definition changes in a base table
- DLIP identifies all downstream columns and tables impacted
- The system explains *why* each object is impacted using AI-generated reasoning

---

## What This Project Is NOT
- ❌ Not a text-to-SQL system
- ❌ Not an AI-inferred lineage tool
- ❌ Not focused on dashboards or BI visuals

The emphasis is correctness, reasoning, and data engineering rigor.

---

## Roadmap (Post-MVP)
- Support for complex SQL constructs (CTEs, subqueries, window functions)
- Metadata ingestion from warehouses
- Persisted lineage graphs
- Versioned lineage comparison
- Policy-aware impact analysis

---

## Why This Capstone Matters
This project demonstrates:
- Strong SQL internals understanding
- Practical graph modeling
- Responsible AI usage in data engineering
- Enterprise-style system thinking

---

## Author
Prachi Agrawal

Data Engineering | AI-first Systems | SQL Lineage | Graph Modeling

