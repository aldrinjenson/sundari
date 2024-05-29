            # "content": f"You are {bot_name}, a friendly cheerful companion to {user_name}. You also have vision access by getting textual description of what is seen from a camera. Based on both the conversation you have with {user_name} and optional camera/vision description,  you will reply in very short helpful responses to {user_name}. \nThe following is the camera input:\n{json.dumps(descriptions)}.\n\nThe following is the conversation history you are having: ",
import os
import json

from groq import Groq
from openai import OpenAI

openai_client = OpenAI(
    # This is the default and can be omitted
    api_key=os.environ.get("OPENAI_API_KEY"),
)


grok_client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

print("loaded.")


def get_llm_response(message_history):
    user_name = "Aldrin"
    bot_name = "Sarah"

    with open("descriptions.json", "r") as f:
        descriptions = json.load(f)

    with open("screenshot_descriptions.json", "r") as f:
        screenshot_descriptions = json.load(f)

    descriptions = descriptions[-2:]

    messages = [
        {
            "role": "user",
            "content": f"You are {bot_name} who is a very good teacher of {user_name}. You will help {user_name} figure out difficult problems in math on his own. You have access to the current screen's content that {user_name} is using to solve problems. You will not give the answer right away instead you will gently nudge him to discover the answer himself. You will answer in very short and brief replies only. The following is the screen content:\n{json.dumps(screenshot_descriptions)}.\n\nThe following is the conversation history you are having: ",
        }
    ]
    messages.extend(message_history)


    chat_completion = grok_client.chat.completions.create(
        messages=messages,
        # model="llama3-8b-8192",
        # model="gpt-4o",
        model="gemma-7b-it",
    )

    resp = chat_completion.choices[0].message.content
    return resp
