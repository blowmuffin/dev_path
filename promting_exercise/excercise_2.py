import os

from anthropic import Anthropic
from dotenv import load_dotenv

# load enviroment variable
load_dotenv()
my_api_key = os.getenv("ANTHROPIC_API_KEY")

client = Anthropic()


def translate(word, target_language):
    """
    Translates a word to a target language using the Anthropic API.
    """
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=50,
        messages=[
            {
                "role": "user",
                "content": f"Translate the following sentence to {target_language}: {word}",
            }
        ],
    )
    return response.content[0].text


word = input("Enter a word to translate:")
target_language = input("Enter the target language:")
print(translate(word, target_language))
