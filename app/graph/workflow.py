from langgraph.graph import StateGraph, END
from app.graph.state import AgentState
from app.graph.nodes.query_rewrite import query_rewrite_node
from app.graph.nodes.keyword_extract import keyword_extract_node
from app.graph.nodes.schema_recall import schema_recall_node
from app.graph.nodes.table_relation import table_relation_node
from app.graph.nodes.planner import planner_node
from app.graph.nodes.plan_execute import plan_execute_node
from app.graph.nodes.sql_generate import sql_generate_node
from app.graph.nodes.sql_execute import sql_execute_node

def create_graph():
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("query_rewrite", query_rewrite_node)
    workflow.add_node("keyword_extract", keyword_extract_node)
    workflow.add_node("schema_recall", schema_recall_node)
    workflow.add_node("table_relation", table_relation_node)
    workflow.add_node("planner", planner_node)
    workflow.add_node("plan_execute", plan_execute_node)
    workflow.add_node("sql_generate", sql_generate_node)
    workflow.add_node("sql_execute", sql_execute_node)

    # Define edges
    workflow.set_entry_point("query_rewrite")
    workflow.add_edge("query_rewrite", "keyword_extract")
    workflow.add_edge("keyword_extract", "schema_recall")
    workflow.add_edge("schema_recall", "table_relation")
    workflow.add_edge("table_relation", "planner")
    workflow.add_edge("planner", "plan_execute")
    workflow.add_edge("plan_execute", "sql_generate")
    workflow.add_edge("sql_generate", "sql_execute")
    workflow.add_edge("sql_execute", END)

    # Compile
    app = workflow.compile()
    return app
