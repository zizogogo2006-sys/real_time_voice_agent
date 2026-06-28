from fastapi import FastAPI, WebSocket
from .database import init_db
from .llm_engine import generate_response

app = FastAPI(title="Voice AI Agent")

@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/")
def health_check():
    return {"status": "healthy"}

@app.websocket("/stream")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            # Process Twilio media stream here
            response_text = generate_response("hello")
            await websocket.send_text(response_text)
    except Exception:
        pass
