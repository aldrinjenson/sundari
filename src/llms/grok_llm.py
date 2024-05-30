
import os
from groq import Groq

grok_client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def get_grok_response(messages):
    chat_completion = grok_client.chat.completions.create(
        messages=messages,
        model="llama3-8b-8192",
    )

    resp = chat_completion.choices[0].message.content
    return resp
