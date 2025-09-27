from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from llm import answer_question

app = FastAPI()

@app.post("/ask")
async def ask_question(request: Request):
    try:
        data = await request.json()
        question = data.get("question")

        if not question:
            return JSONResponse(status_code=400, content={"error": "Question is required."})

        answer = answer_question(question)
        return {"answer": answer}

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@app.get("/")
async def get_index():
    return FileResponse("frontend/index.html")