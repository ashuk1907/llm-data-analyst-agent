# LLM Data Analyst Agent

An educational portfolio project that lets users ask plain-English questions about CSV and SQLite data. The app uses an LLM tool-calling workflow to request Pandas or read-only SQL analysis, then displays an answer, result table, and a basic Plotly chart in Streamlit.

## Features

- Load three included sample CSV datasets or upload your own CSV (20 MB limit).
- Query the included SQLite database.
- Ask questions in plain English.
- LLM chooses a Pandas or SQL tool based on the selected data source.
- Read-only SQL execution and expression-level Pandas validation.
- Limited retry loop when tool execution fails.
- Result table and automatic basic Plotly chart.
- Small benchmark script and tests.

## Project structure

```text
llm_data_analyst_agent/
├── app/
│   ├── agent.py
│   ├── charts.py
│   ├── data_loader.py
│   └── sql_tools.py
├── data/
│   ├── sales.csv
│   ├── employees.csv
│   ├── customers.csv
│   └── sample_analytics.db
├── tests/
├── .env.example
├── benchmark.py
├── requirements.txt
├── streamlit_app.py
└── README.md
```

## Setup

Python 3.10+ is recommended.

1. Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\\Scripts\\activate
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Create your local environment file:

   ```bash
   cp .env.example .env
   ```

   On Windows, copy `.env.example` to `.env` manually. Add your API key to `.env`:

   ```text
   OPENAI_API_KEY=your_real_key
   OPENAI_MODEL=gpt-4o-mini
   ```

   Never commit `.env` or share your API key. API usage may incur charges; check your provider's current pricing and usage limits.

4. Start the application:

   ```bash
   streamlit run streamlit_app.py
   ```

## Example questions

For `sales.csv`:
- What is the total sales?
- Show total sales by region.
- Which product has the highest total sales?
- Show monthly sales.

For `employees.csv`:
- What is the average annual salary by department?
- Which department has the most employees?

For `customers.csv`:
- How many customers are in each state?
- Which industry has the most customers?

## Run tests

```bash
pytest -q
```

## Run benchmark

```bash
python benchmark.py
```

The benchmark makes real LLM calls and requires a configured API key. It reports only the cases included in `benchmark.py`; it is a starter evaluation, not a statistically robust performance claim.

## Architecture

1. Streamlit collects the question and selected data source.
2. The app provides the LLM with the question and available schema.
3. The LLM requests either the Pandas analysis tool or the SQL tool.
4. The Python app validates and runs the tool request.
5. Tool output is returned to the LLM to produce a natural-language explanation.
6. Streamlit displays the explanation, table, and chart.

## Important security note

This is a learning/portfolio starter, not a production-secure arbitrary-code execution service.

- The Pandas tool accepts an AST-restricted expression and uses `eval` with restricted built-ins. This is a guardrail, **not a hardened sandbox**.
- Do not expose this app publicly or run it with sensitive/untrusted datasets as-is.
- For production, move generated-code execution into a separate isolated container or sandbox service with no secrets, no network, read-only mounts, CPU/memory limits, process limits, and a short timeout. Prefer a small set of predefined analytical operations over arbitrary code execution.
- SQL execution is limited to read-only SQLite connections and SELECT/WITH statements, but production deployments still need query timeouts, row limits, and stronger query policy controls.
- Add authentication, authorization, audit logs, and data privacy controls before handling real business data.

## Benchmark methodology

The included benchmark contains one known-answer question per sample dataset. It compares the numeric result with a known expected value. Expand it with more questions, edge cases, null values, date filters, multi-table joins, and chart correctness checks before reporting a meaningful accuracy score.

## Suggested next improvements

- Add schema discovery for uploaded files and multiple SQL tables.
- Support clarification questions for ambiguous prompts.
- Add chart selection based on the user's requested visualization.
- Record generated queries and tool errors for debugging.
- Add Docker-based isolated execution before accepting untrusted code.
- Add a larger benchmark with exact, numeric-tolerance, and semantic grading.
