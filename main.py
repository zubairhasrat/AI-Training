from dotenv import load_dotenv
from anthropic import Anthropic
import os

load_dotenv()

anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
model = "claude-sonnet-4-0"
client = Anthropic(api_key=anthropic_api_key)

def add_user_message(messages, text):
    messages.append({"role": "user", "content": text})

def add_assistant_message(messages, text):
    messages.append({"role": "assistant", "content": text})

def chat(messages, system=None, temperature=1.0, stop_sequences=[]):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences,
    }
    
    if system:
        params["system"] = system
    print(params)
    message = client.messages.create(**params)
    return message.content[0].text

messages = []
# add_user_message(messages, "what is the capital of France?")

# response_text = chat(messages)

# add_assistant_message(messages, response_text)

# add_user_message(messages, "what is the population of France?")

# final_response = chat(messages)

# add_assistant_message(messages, final_response)

# live chat
# while True:
#     user_input = input("write your message: ")
#     if user_input.lower() == "quit":
#         break
#     add_user_message(messages, user_input)
#     llm_response = chat(messages)
#     add_assistant_message(messages, llm_response)
#     print(llm_response)

# system prompt exercise

# system_prompt = "you are python engineer who write consize code, don't include any comments or explanations"
# add_user_message(messages, "write a function that prints 'Hello, World!'")
# llm_response = chat(messages, system=system_prompt)
# print(llm_response)


with client.messages.stream(
    model=model,
    max_tokens=100,
    messages=[
        {"role": "user", "content": "Hello, how are you?"}
    ],
    temperature=1.0
) as stream:
    print("Streaming response:")
    for text in stream.text_stream:
        print(text, end="", flush=True)