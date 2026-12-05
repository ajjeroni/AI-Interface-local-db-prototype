from app.repositories.conversation_repository import (
    create_conversation,
    get_conversation,
    get_conversations
)
from app.repositories.message_repository import (
    create_message,
    get_messages
)

# Test conversation repository
conversation_id = create_conversation()

print("Created conversation:", conversation_id)
print("Conversation:", dict(get_conversation(conversation_id)))
print("All conversations:", [
    dict(row) for row in get_conversations()
])

# Test message repository
create_message(conversation_id, "user", "Hello!")
create_message(conversation_id, "assistant", "How can I help?")

print("Messages:", [
    dict(row) for row in get_messages(conversation_id)
])
