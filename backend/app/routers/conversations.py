from fastapi import APIRouter, HTTPException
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


@router.get("/{conversation_id}")
def get_conversation(conversation_id: int):
    try:
        return conversation_service.get_conversation(conversation_id)
    except conversation_service.ConversationNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

