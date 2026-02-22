from fastapi import FastAPI

app = FastAPI(title="Conversation Audit API")

@app.get("/")
async def root():
    return {"message": "Audit Kit active"}

@app.post("/audit")
async def start_audit(data: dict):
    return {"status": "started", "run_id": "audit-456"}
