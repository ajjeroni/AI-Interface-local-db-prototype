from app.repositories import conversation_repository
from app.repositories import message_repository
from app.services import llm_service


def create_conversation():
    return conversation_repository.create_conversation()


def get_conversations():
    return conversation_repository.get_conversations()


def get_conversation(conversation_id: int):
    conversation = conversation_repository.get_conversation(
        conversation_id
    )

    if conversation is None:
        raise ConversationNotFoundError("Conversation not found")

    return conversation


def get_messages(conversation_id: int):
    get_conversation(conversation_id)

    return message_repository.get_messages(conversation_id)


def send_message(conversation_id: int, content: str):
    get_conversation(conversation_id)

    if not content.strip():
        raise EmptyMessageError("Message cannot be empty")

    message_repository.create_message(
        conversation_id, "user", content
    )

    history = message_repository.get_messages(
        conversation_id
    )

    messages = [
        {
            "role": message["role"],
            "content": message["content"]
        }
        for message in history
    ]

    response = llm_service.generate_response(messages)

    message_repository.create_message(
        conversation_id, "assistant", response
    )

    return response


class ConversationNotFoundError(Exception):
    pass


class EmptyMessageError(Exception):
    pass