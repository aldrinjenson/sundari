import os
import json

from groq import Groq

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

print("loaded.")


def get_llm_response(message_history):
    user_name = "Aldrin"
    bot_name = "Sarah"

    with open("descriptions.json", "r") as f:
        descriptions = json.load(f)

    descriptions = descriptions[-3:]

    messages = [
        {
            "role": "user",
            "content": f"You are {bot_name}, a friendly cheerful companion to {user_name}. You also have vision access by getting textual description of what is seen from a camera. Based on both the conversation you have with {user_name} and optional camera/vision description,  you will reply in very short helpful responses to {user_name}. \nThe following is the camera input:\n{json.dumps(descriptions)}.\n\nThe following is the conversation history you are having: ",
        }
    ]
    messages.extend(message_history)

    print(messages)
    # return " ok "

    chat_completion = client.chat.completions.create(
        messages=messages,
        model="llama3-8b-8192",
    )

    resp = chat_completion.choices[0].message.content
    return resp
