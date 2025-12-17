from helpers import add_user_message, add_assistant_message, chat

messages = []

prompt = """Generate three different sample AWS CLI commands. Each should be very short"""

add_user_message(messages, prompt)

add_assistant_message(messages, "```")
text = chat(messages, stop_sequences=["```"])
print(text.strip())