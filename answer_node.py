from langchain_openai import ChatOpenAI
from config import Config
from state import AgentState

llm=ChatOpenAI(temperature=0.7)

def answer_node(state:AgentState)->AgentState:
    context="\n".join(state.get("context",[]))
    prompt=f"""
     Answer the question based on the following context:
     Context:{context}
     Question:{state['question']}
     Answer the question based on the context provided. If the answer is not present in the context, say "I don't know".
     """
    
    answer=llm.invoke(prompt).content.strip()

    return {
        "answer":answer
    }
