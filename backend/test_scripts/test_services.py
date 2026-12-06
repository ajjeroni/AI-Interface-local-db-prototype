from app.services import conversation_service

conversation_id = conversation_service.create_conversation()

response = conversation_service.send_message(
    conversation_id,
    "My name is Adan."
)
print(response)

response = conversation_service.send_message(
    conversation_id,
    "What is my name?"
)
print(response)

for message in conversation_service.get_messages(conversation_id):
    print(dict(message))