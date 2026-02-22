from fastapi import FastAPI
from pydantic import BaseModel
from graph import build_graph

app = FastAPI(
    title="Agentic RAG API",
    description="LangGraph Agent with MySQL + Hybrid RAG",
    version="1.0.0"
)


class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str


@app.post("/ask", response_model=AnswerResponse)
def run_agent(request: QuestionRequest):
    result=build_graph().invoke(
        {"question": request.question}
    )

    return AnswerResponse(answer=result["answer"])


