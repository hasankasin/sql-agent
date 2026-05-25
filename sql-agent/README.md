# SQL Agent

> A natural-language-to-SQL agent that connects to a real database, generates queries from plain English, executes them, and explains the results. Self-corrects when SQL errors occur.

![Architecture](docs/images/architecture.png)

---

## What This Project Demonstrates

The most useful AI agent for data teams. Demonstrates:

- **Schema-aware LLM prompting** — agent inspects the DB to know what tables/columns exist
- **ReAct pattern** — reasoning + acting in a loop (think → query → observe → repeat)
- **Self-correction** — if SQL fails, agent reads the error and tries again
- **Safe execution** — read-only queries only, query timeouts, row limits
- **Conversational memory** — follow-up questions reference earlier context
- **Result explanation** — agent describes what it found in plain English

## The Business Problem

In every company, the same scene plays out daily:

- **Sales VP:** "What was our revenue from European customers last quarter?"
- **Analyst:** *(writes SQL for 10 minutes)* "$2.4M"
- **Sales VP:** "What about excluding the test accounts?"
- **Analyst:** *(writes more SQL for 5 minutes)*

The analyst becomes a human SQL compiler. A SQL Agent lets non-technical people query the database directly, freeing analysts for harder work.

## Why an Agent (Not Just Text-to-SQL)?

**Text-to-SQL** (single shot): user asks question → LLM generates SQL → execute. Brittle: if SQL fails, you fail.

**Agent** (multi-step loop):
1. LLM reasons: "I need to query the orders table"
2. LLM generates SQL
3. Execute
4. If error: LLM reads error, fixes query, retries
5. If success: LLM explains results to user

The loop is what makes this production-viable. Real databases have weird columns, edge cases, dialect differences. Agents handle them.

## Tool Selection

### LangChain SQL Agent

LangChain has a built-in SQL agent that knows the patterns: schema introspection, query generation, error handling. Saves 80% of the boilerplate.

### OpenAI GPT-4 / Anthropic Claude

Best models for SQL generation in 2026. The project supports both via env var. Claude tends to write cleaner SQL; GPT-4 has better tool use stability. Pick based on your workload.

### Postgres

Same database as the Data Engineering portfolio's Project 1. The SQL Agent queries the same e-commerce schema, so you can ask "What's our top-selling product?" against real-ish data.

### Gradio

Simpler than Streamlit for chat interfaces with structured outputs. Good for showing SQL + results side-by-side.

## Architecture Walkthrough

![Architecture](docs/images/architecture.png)

1. User asks a question in plain English
2. Schema Loader inspects Postgres, builds a description of tables/columns
3. Agent loop:
   - Plan: "What tables do I need? What's the SQL pattern?"
   - Generate SQL
   - Validate syntax (LangChain's `QuerySQLCheckerTool`)
   - Execute (with row limit and timeout)
   - On error: read error, fix, retry (max 3 attempts)
4. Format output: show SQL, show table, show natural-language explanation

## How to Run It

```bash
git clone https://github.com/YOUR_USERNAME/sql-agent.git
cd sql-agent
cp .env.example .env  # set OPENAI_API_KEY

docker compose up -d

# Load sample e-commerce data
docker compose exec api python -m src.db.seed

# Open the UI
open http://localhost:7860
```

Then ask:
- "Show me the top 5 customers by total spend"
- "How many orders were placed in the last 30 days?"
- "What's the average order amount by country?"

## What Would Be Different in Production

- **Read-only role** — never grant write permissions to the agent
- **Query cost estimation** — for big warehouses (BigQuery), estimate cost before running
- **Row-level security** — multi-tenant data needs WHERE clauses injected
- **Caching** — same question hits same cache for hours
- **Result size limits** — never return millions of rows to the LLM
- **Audit logs** — every query logged with user, question, SQL, timestamp
- **Slack/Teams integration** — chat with the agent from inside work tools

## License

MIT.

---

**Built by Hasan · Part of a 5-project AI Agent portfolio.**
