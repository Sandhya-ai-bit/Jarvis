from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

def ask_openai(question):
    response = client.responses.create(
        model="gpt-6.2-astra",
        instructions="You are Jarvis, a helpful virtual assistant.",
        input=question
    )

    return response.output_text

if __name__ == "__main__":
    answer = ask_openai("What is coding?")
    print(answer)