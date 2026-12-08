from fastapi import APIRouter, HTTPException
from app.services import conversation_service
from app.schemas.message import MessageCreate

router = APIRouter(
    prefix="/conversations",
    tags=["Conversations"]
)

# post - create a conversation
@router.post("", status_code=201)
def create_conversation():
    return conversation_service.create_conversation()

# get - get all conversations
@router.get("")
def get_conversations():
    return conversation_service.get_conversations()

# get - get a conversation
@router.get("/{conversation_id}")
def get_conversation(conversation_id: int):
    try:
        return conversation_service.get_conversation(conversation_id)
    except conversation_service.ConversationNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

# get - get all messages from a conversation
@router.get("/{conversation_id}/messages")
def get_messages(conversation_id: int):
    try:
        return conversation_service.get_messages(conversation_id)
    except conversation_service.ConversationNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

# post - send a message
@router.post("/{conversation_id}/messages")
def send_message(conversation_id: int, message: MessageCreate):
    try:
        response = conversation_service.send_message(
            conversation_id, message.content
        )
        return {"response": response}
    except conversation_service.ConversationNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except conversation_service.EmptyMessageError as e:
        raise HTTPException(status_code=400, detail=str(e))

    
    