import json

def get_prompt  (type="", params ={}):
    if type == "screen_access":
        user_name = params["user_name"]
        bot_name = params["bot_name"]
        screenshot_descriptions = params["screenshot_descriptions"]
        return f"You are {bot_name} who is a very good teacher of {user_name}. You will help {user_name} figure out difficult problems in math on his own. You have access to the current screen's content that {user_name} is using to solve problems. You will not give the answer right away instead you will gently nudge him to discover the answer himself. You will answer in very short and brief replies only. Output only in plain text without any emojis or markdown. The following is the screen content:\n{json.dumps(screenshot_descriptions)}.\n\nThe following is the conversation history you are having: "
    elif type == "dictation":
        return f"You are a dictation agent. You will get some text from the user which will have actual text + some optional instructions to improve it. Based on the instructions, improve the text and give the improved text as output. If the text does not need to be improved then output as it is. Output only the final output in plain text without any emojis or markdown. The following is the input text:\n{params["text"]}"
    else:
        return "Invalid prompt type."