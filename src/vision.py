import os
import json
import google.generativeai as genai


def configure_gemini_api():
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])

configure_gemini_api()

def upload_to_gemini(path, mime_type=None):
    """Uploads the given file to Gemini."""
    print("Uploading file")
    file = genai.upload_file(path, mime_type=mime_type)
    print(f"Uploaded file '{file.display_name}' as: {file.uri}")
    return file


def create_model():
    """Creates and configures the Gemini model."""
    generation_config = {
        "temperature": 1,
        "top_p": 0.95,
        "top_k": 64,
        "max_output_tokens": 8192,
        "response_mime_type": "text/plain",
    }
    safety_settings = []

    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash-latest",
        safety_settings=safety_settings,
        generation_config=generation_config,
    )
    return model


def describe_image( image_path, model=create_model(), mime_type="image/jpeg"):
    """Uploads an image and gets a description using Gemini API."""
    image_file = upload_to_gemini(image_path, mime_type)

    with open("descriptions.json", "r") as f:
        past_descriptions = json.load(f)

    past_descriptions = past_descriptions[-2:]

    chat_session = model.start_chat(
        history=[
            {
                "role": "user",
                "parts": [
                    "You are an agent that is very good at describing screenshots which often contain symbols or math questions.",
                    (
                        "These are past descriptions: " + json.dumps(past_descriptions)
                        if len(past_descriptions)
                        else "No past descriptions"
                    ),
                    "Describe this new screenshot in detail and compare with past image descriptions when applicable. Note: only describe the image. Don't make any interpretations. When you have any sides which are marked, please describe them as well. When describing trigonometric or triangle problems having variables, describe such that it is clear which side is adjacent. eg: side PQ of 4 unit length and PQ is adjacent to angle X ",
                    image_file,
                ],
            },
        ]
    )

    response = chat_session.send_message("Please describe this image.")

    text = response._result.candidates[0].content.parts[0].text
    print("description = ", text)
    os.remove(image_path)
    return text
