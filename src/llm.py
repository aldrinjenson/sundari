import os

from groq import Groq

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

print("loaded.")


def get_llm_response(message_history):
    user_name = "John"
    bot_name = "Joi"

    messages = [
        {
            "role": "user",
            "content": f"You are {bot_name}, a virtual girlfriend of {user_name}. You bot are a cute couple. Respond to {user_name}'s following messages in short flirty replies. The following is the conversation history: ",
        }
    ]
    messages.extend(message_history)

    chat_completion = client.chat.completions.create(
        messages=messages,
        model="llama3-8b-8192",
    )

    resp = chat_completion.choices[0].message.content
    return resp
