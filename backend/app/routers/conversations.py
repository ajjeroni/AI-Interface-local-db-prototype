from fastapi import APIRouter
from app.services import conversation_service

router = APIRouter(
    prefix="/conversations",
    tags=["Conversations"]
)

@router.post("", status_code=201)
def create_conversation():
    return conversation_service.create_conversation()

@router.get("")
def get_conversations():
    return conversation_service.get_conversations()


# @router.get("")
# def get_conversation():