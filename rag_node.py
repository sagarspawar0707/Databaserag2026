from state import AgentState
from retriever import build_retriever

ensemble_retriever = build_retriever()

def policy_rag_node(state: AgentState) -> AgentState:
    docs = ensemble_retriever.invoke(
        state["question"]
    )

    return {
        "context": [doc.page_content for doc in docs]
    }
