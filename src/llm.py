import json


from src.llms.gemini_llm import get_gemini_response
from src.llms.openai_llm import get_openai_response
from src.llms.grok_llm import get_grok_response
from src.prompts import get_prompt

print("loaded models.")


def get_llm_response(message_history, model="gemini", params={}):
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
            # "content": get_prompt(
            #     "screen_access",
            #     {
            #         "user_name": user_name,
            #         "bot_name": bot_name,
            #         "screenshot_descriptions": screenshot_descriptions,
            #     },
            # ) ,
            "content": get_prompt("dictation", {"text": params["text"]}),
        }
    ]
    messages.extend(message_history)

    if model == "gemini":
        response = get_gemini_response(messages)
    elif model == "openai":
        response = get_openai_response(messages)
    elif model == "grok":
        response = get_grok_response(messages)
    else:
        raise ValueError("Invalid model")
    return response


