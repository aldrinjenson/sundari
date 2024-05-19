from src.llm import get_llm_response
from src.tts import synthesize_speech
from utils.logger import log_to_file
import subprocess
from utils.misc import clean_text

message_history = []


def handle_communication(transcript):

    print(transcript)
    message_history.append({"role": "user", "content": transcript})
    log_to_file(f"Human: {transcript}")
    llm_response = get_llm_response(message_history)

    # translated = translate_client.translate(
    #     values=transcript, target_language="en-US", source_language="ml-IN"
    # )
    # translated_text = translated["translatedText"]
    # print(translated_text)
    # llm_response = get_llm_response(translated_text)
    # print(llm_response)
    # translated = translate_client.translate(
    #     values=llm_response, target_language="ml-IN", source_language="en-US"
    # )
    # translated_llm_response = translated["translatedText"]
    # translated_llm_response = clean_text(translated_llm_response)
    # print(translated_llm_response)
    # log_to_file(f"AI: {translated_llm_response}\n")
    log_to_file(f"AI: {llm_response}\n")
    message_history.append({"role": "assistant", "content": llm_response})

    # temp_output_file_name = synthesize_speech(translated_llm_response)
    temp_output_file_name = synthesize_speech(llm_response)
    subprocess.run(
        ["afplay", temp_output_file_name],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    print("speech generated")
