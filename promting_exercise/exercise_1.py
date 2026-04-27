# LOADING API KEY FROM .env FILE
import os

from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("ANTHROPIC_API_KEY")

# loading anthropic
from anthropic import Anthropic

# setting up the client
client = Anthropic(api_key=my_api_key)

# using the client to send a message
our_first_message = client.messages.create(
    model="claude-opus-4-6",
    max_tokens=60,
    temperature=0.8,
    messages=[
        {
            "role": "user",
            "content": " please tell me a YOUR MAMA joke ",
        }
    ],
)

print(our_first_message.content[0].text)
