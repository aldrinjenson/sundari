import os

import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")


def get_gemini_response(messages=[]):
    for message in messages:
        if "content" in message:
            message["parts"] = [message["content"]]
            del message["content"]
        if message["role"] == "assistant":
            message["role"] = "model"
    # print(messages)
    

    resp = model.generate_content(messages, stream=False)
    return resp.text
