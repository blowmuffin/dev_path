import os

from anthropic import Anthropic, AsyncAnthropic, AsyncMessageStream
from anthropic.types.beta.beta_text_editor_code_execution_tool_result_block import (
    Content,
)
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("ANTHROPIC_API_KEY")
# Initialize the Anthropic client
client = Anthropic()

# ANSI color codes
BLUE = "\033[94m"
GREEN = "\033[92m"
RESET = "\033[0m"


def chatbot_using_claude():
    chat = []
    while True:
        user_input = input(f"{BLUE}You: {RESET}")

        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        chat.append({"role": "user", "content": user_input})

        print(f"{GREEN}Claude:{RESET}", end="", flush=True)

        stream = client.messages.create(
            model="claude-haiku-4-5", max_tokens=150, messages=chat, stream=True
        )

        bot_response = ""
        for chunk in stream:
            if chunk.type == "content_block_delta":
                Content = chunk.delta.text
                print(f"{GREEN}{Content}{RESET}", end="", flush=True)
                bot_response += Content

        print()

        chat.append({"role": "assistant", "content": bot_response})


if __name__ == "__main__":
    chatbot_using_claude()
