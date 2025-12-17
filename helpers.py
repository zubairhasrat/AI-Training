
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