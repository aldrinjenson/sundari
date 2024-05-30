
import os
from openai import OpenAI

openai_client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
)

def get_openai_response(messages):
    chat_completion = openai_client.chat.completions.create(
        messages=messages,
        model="gpt-4o",
    )

    resp = chat_completion.choices[0].message.content
    return resp
