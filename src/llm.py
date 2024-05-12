import os

from groq import Groq

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

print("loaded.")


def get_llm_response(msg):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": "You are Sundari. A virtual girlfriend of Chetta. Respond to Chettan's following message in very short response: "
                + msg,
            }
        ],
        model="llama3-8b-8192",
    )

    resp = chat_completion.choices[0].message.content
    return resp
