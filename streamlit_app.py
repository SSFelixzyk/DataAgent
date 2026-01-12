import streamlit as st
import asyncio
import pandas as pd
from app.graph.workflow import create_graph

# Page Config
st.set_page_config(page_title="Alibaba DataAgent", layout="wide")
st.title("🤖 Alibaba DataAgent (Python Version)")

# Initialize Graph
if "graph" not in st.session_state:
    st.session_state.graph = create_graph()

# Sidebar - Schema View
with st.sidebar:
    st.header("Database Schema")
    st.info("Connected to: SQLite (test.db)")
    st.subheader("Table: sales")
    st.markdown("""
    - **id**: int
    - **product_name**: text
    - **category**: text
    - **amount**: float
    - **region**: text
    - **sale_date**: date
    """)

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "details" in message:
            with st.expander("Intermediate Steps"):
                st.write("**Extracted Keywords:**", message["details"].get("keywords"))
                st.write("**Table Relations:**", message["details"].get("relations"))
                st.write("**Execution Plan:**", message["details"].get("plan"))
        if "sql" in message:
            st.code(message["sql"], language="sql")
        if "data" in message:
            st.dataframe(message["data"])

# User Input
if prompt := st.chat_input("Ask a question about your data..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Process with Agent
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Run Graph
            initial_state = {
                "input": prompt,
                "agent_id": "demo_agent",
                "chat_history": []
            }
            
            # Run async graph in sync streamlit
            result = asyncio.run(st.session_state.graph.ainvoke(initial_state))
            
            # Display Result
            st.markdown(f"**Rewritten Query:** {result.get('rewritten_query')}")
            
            with st.expander("Intermediate Steps"):
                st.write("**Extracted Keywords:**", result.get("extracted_keywords"))
                st.write("**Table Relations:**", result.get("table_relations"))
                st.write("**Execution Plan:**", result.get("plan"))
            
            sql_query = result.get("sql_query")
            if sql_query:
                st.code(sql_query, language="sql")
            
            sql_result = result.get("sql_result")
            if sql_result:
                df = pd.DataFrame(sql_result)
                st.dataframe(df)
            elif result.get("error_message"):
                st.error(f"Error: {result.get('error_message')}")

            # Save to history
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"**Rewritten Query:** {result.get('rewritten_query')}",
                "sql": sql_query,
                "data": df if sql_result else None,
                "details": {
                    "keywords": result.get("extracted_keywords"),
                    "relations": result.get("table_relations"),
                    "plan": result.get("plan")
                }
            })
