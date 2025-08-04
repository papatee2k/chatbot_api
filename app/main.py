from fastapi import FastAPI
from app.routes import chat_routes

app = FastAPI()

# Include chat routes
app.include_router(chat_routes.router, prefix="/chat", tags=["Chatbot"])

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to your chatbot API!"}