"""SQL agent built on LangChain's SQL toolkit."""
import os

from langchain.agents import AgentExecutor, create_sql_agent
from langchain.agents.agent_toolkits import SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI


SYSTEM_PREFIX = """You are a SQL expert assistant working with a PostgreSQL database.

Rules:
1. NEVER write INSERT, UPDATE, DELETE, DROP, ALTER, CREATE statements. Read-only only.
2. Always limit results to 100 rows unless asked for more.
3. If a query errors, read the error message carefully and fix the query.
4. For aggregations, always include relevant GROUP BY columns.
5. When asked about "last month" or relative dates, use CURRENT_DATE.
6. After getting results, explain them in plain English.

Available tables and columns:
{table_info}
"""


def build_agent() -> AgentExecutor:
    """Build the SQL agent."""
    db_url = os.getenv("DB_URL", "postgresql://agent_user:agent_pass@postgres:5432/ecommerce")
    db = SQLDatabase.from_uri(db_url)
    
    llm = ChatOpenAI(
        model=os.getenv("LLM_MODEL", "gpt-4-turbo"),
        temperature=0,
    )
    
    toolkit = SQLDatabaseToolkit(db=db, llm=llm)
    
    agent = create_sql_agent(
        llm=llm,
        toolkit=toolkit,
        verbose=True,
        agent_type="openai-tools",
        max_iterations=5,
        early_stopping_method="generate",
    )
    return agent


def query(question: str) -> dict:
    """Run a question through the agent."""
    agent = build_agent()
    
    intermediate_steps = []
    
    try:
        result = agent.invoke({"input": question})
        
        # Try to extract the SQL that was run
        sql_used = ""
        for step in result.get("intermediate_steps", []):
            if hasattr(step[0], "tool") and "query" in step[0].tool.lower():
                sql_used = step[0].tool_input
                break
        
        return {
            "answer": result.get("output", ""),
            "sql": sql_used if isinstance(sql_used, str) else str(sql_used),
        }
    except Exception as e:
        return {
            "answer": f"I couldn't answer that. Error: {e}",
            "sql": "",
        }
