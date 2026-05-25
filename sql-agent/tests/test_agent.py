"""Tests for the SQL agent. Most require live DB+OpenAI; here are unit-style."""
from src.agent.sql_agent import SYSTEM_PREFIX


def test_prompt_includes_safety_rules():
    """The system prompt must forbid write operations."""
    assert "NEVER write INSERT" in SYSTEM_PREFIX
    assert "Read-only" in SYSTEM_PREFIX


def test_prompt_includes_row_limit():
    """The prompt must enforce a row limit."""
    assert "100 rows" in SYSTEM_PREFIX
