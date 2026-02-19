from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
from tools import tool_save_memory, tool_get_memory, tool_calculate
from router_logic import analyze_prompt

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# ✅ ADD CORS MIDDLEWARE (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allows frontend (localhost:5173)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Model
class QueryRequest(BaseModel):
    prompt: str

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Main Route
@app.post("/agent/query")
def agent_query(request: QueryRequest, db: Session = Depends(get_db)):
    result = analyze_prompt(request.prompt)

    if result[0] == "calculator":
        response = tool_calculate(result[1])
        return {
            "original_prompt": request.prompt,
            "chosen_tool": "calculator",
            "tool_input": result[1],
            "response": response
        }

    if result[0] == "memory_save":
        _, key, value = result
        response = tool_save_memory(db, key, value)
        return {
            "original_prompt": request.prompt,
            "chosen_tool": "memory_save",
            "tool_input": key,
            "response": response
        }

    if result[0] == "memory_read":
        _, key = result
        response = tool_get_memory(db, key)
        return {
            "original_prompt": request.prompt,
            "chosen_tool": "memory_read",
            "tool_input": key,
            "response": response
        }

    return {"error": "I do not have a tool for that."}
