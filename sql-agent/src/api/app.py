"""Gradio chat interface for the SQL agent."""
import gradio as gr

from src.agent.sql_agent import query


def chat(message, history):
    """Process a user question and return formatted response."""
    result = query(message)
    
    response = result["answer"]
    if result["sql"]:
        response += f"\n\n```sql\n{result['sql']}\n```"
    
    return response


def main():
    demo = gr.ChatInterface(
        fn=chat,
        title="🤖 SQL Agent",
        description="Ask questions about the e-commerce database in plain English.",
        examples=[
            "How many customers do we have?",
            "What's the total revenue from delivered orders?",
            "Show me the top 5 customers by total spend",
            "Average order amount by country",
            "Which product category sells the most?",
        ],
        theme="soft",
    )
    
    demo.launch(server_name="0.0.0.0", server_port=7860, share=False)


if __name__ == "__main__":
    main()
