from fastapi import APIRouter, Body
from app.services.chat_service import process_message

router = APIRouter()

@router.post("/")
def chat_endpoint(message: str = Body(..., embed=True)):
    return process_message(message)