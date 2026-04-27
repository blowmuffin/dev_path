import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("ANTHROPIC_API_KEY")

client = Anthropic()


def generate_questions():
    while True:
        topic = input("What topic would you like to think about? : ")

        if topic.lower() == "quit":
            print("conversation ended.")
            break
        num_questions = int(
            input("how many number of question u would like to answer? :")
        )

        questions = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=150,
            stop_sequences=[f"{num_questions + 1}"],
            system=f"you are davinchi people come to you for getting thought provoking questions , questions that would make them think for hours . tho they will provide you the topic in which they would like to think about . the number of questions should not be more that {num_questions + 1} ",
            temperature=0.75,
            messages=[
                {
                    "role": "user",
                    "content": f"generate thought-provoking questions about provided {topic} , genereate as many questions as {num_questions}",
                }
            ],
        )
        print(questions.content[0].text)


generate_questions()
