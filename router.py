from langchain_openai import ChatOpenAI
from state import AgentState
from config import Config
# LLM (env is already loaded in config.py)
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

def router_node(state: AgentState) -> AgentState:
    """
    LangGraph router node.
    Decides whether the question is related to orders or policies.
    """

    prompt = f"""
    Classify the user question into one of the following categories:
    - order : questions related to orders
    - policy : questions related to policies

    Question:
    {state['question']}

    Answer with only one word: order or policy.
    """

    decision = llm.invoke(prompt).content.strip().lower()

    # Safety fallback
    if decision not in ("order", "policy"):
        decision = "policy"

    return {
        "route": decision
    }

 