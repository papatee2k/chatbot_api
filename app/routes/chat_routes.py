from fastapi import APIRouter
from pydantic import BaseModel
from app.api.openai_api import get_openai_response

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/")
async def chat(request: ChatRequest):
    response = await get_openai_response(request.message)
    return {"response": response}