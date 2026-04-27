import os

from anthropic import Anthropic, Client
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("ANTHROPIC_API_KEY")

Client = Anthropic()

conversation_history = [
    {"role": "user", "content": "i would never eat this again"},
    {"role": "assistant", "content": "negative"},
    {"role": "user", "content": "i love this pizza"},
    {"role": "assistant", "content": "positive"},
    {"role": "user", "content": "this is ok not soo bad not so good"},
    {"role": "assistant", "content": "neutral"},
]


def cli_chatbot():
    while True:
        user_input = input("user : ")

        if user_input.lower() == "quit":
            print("conversation ended.")
            break

        conversation_history.append({"role": "user", "content": user_input})

        response = Client.messages.create(
            model="claude-haiku-4-5", max_tokens=69, messages=conversation_history
        )

        assistant_response = response.content[0].text
        print(f"Assistant:{assistant_response}")
        conversation_history.append(
            {"role": "assistant", "content": assistant_response}
        )


cli_chatbot()
