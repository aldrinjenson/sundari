import json


from src.llms.gemini_llm import get_gemini_response
from src.llms.openai_llm import get_openai_response
from src.llms.grok_llm import get_grok_response

print("loaded models.")


def get_llm_response(message_history, model="gemini"):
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
            "content": f"You are {bot_name} who is a very good teacher of {user_name}. You will help {user_name} figure out difficult problems in math on his own. You have access to the current screen's content that {user_name} is using to solve problems. You will not give the answer right away instead you will gently nudge him to discover the answer himself. You will answer in very short and brief replies only. Output only in plain text without any emojis or markdown. The following is the screen content:\n{json.dumps(screenshot_descriptions)}.\n\nThe following is the conversation history you are having: ",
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


