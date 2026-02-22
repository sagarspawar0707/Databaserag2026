from langgraph.graph import StateGraph, END
from state import AgentState

from router import router_node
from rag_node import policy_rag_node
from answer_node import answer_node
from mysqldb import order_db_node


def build_graph():
    graph = StateGraph(AgentState)

    # -------- Agent Nodes --------
    graph.add_node("router", router_node)
    graph.add_node("policy_tool", policy_rag_node)
    graph.add_node("order_db_tool", order_db_node)
    graph.add_node("answer_tool", answer_node)

    # -------- Entry Point --------
    graph.set_entry_point("router")

    # -------- Conditional Routing --------
    graph.add_conditional_edges(
        "router",                         # ✅ correct node name
        lambda state: state["route"],     # ✅ returns "order" | "policy"
        {
            "order": "order_db_tool",     # ✅ correct node
            "policy": "policy_tool",      # ✅ correct node
        }
    )

    # -------- Final Edges --------
    graph.add_edge("policy_tool", "answer_tool")
    graph.add_edge("order_db_tool", "answer_tool")
    graph.add_edge("answer_tool", END)

    return graph.compile()
