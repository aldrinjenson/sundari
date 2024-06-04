import os
import sys
from time import sleep

from google.cloud import speech
from google.cloud.translate_v2 import Client

from src.asr import ResumableMicrophoneStream, get_current_time
from src.communication import handle_communication
from src.record.screen_record import capture_screenshots_periodically
from utils.thread import run_in_thread

STREAMING_LIMIT = 20000
SAMPLE_RATE = 16000
CHUNK_SIZE = int(SAMPLE_RATE / 10)  # 100ms

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "creds.json"


translate_client = Client(
    target_language="en",
    _http=None,
    client_info=None,
    client_options=None,
)

def print_and_update_transcript(transcript, prev_length):
    sys.stdout.write("\r" + " " * prev_length + "\r")  # Clear the previous line
    sys.stdout.write(transcript)
    sys.stdout.flush()
    return len(transcript) 

def listen_print_loop(responses, stream):
    prev_length = 0
    for response in responses:
        if get_current_time() - stream.start_time > STREAMING_LIMIT:
            stream.start_time = get_current_time()
            break

        if not response.results:
            continue

        result = response.results[0]

        if not result.alternatives:
            continue

        transcript = result.alternatives[0].transcript
        print_and_update_transcript(transcript, prev_length)
        # sys.stdout.write("\r" + transcript + " " * (80 - len(transcript)))
        # sys.stdout.flush()

        result_seconds = 0
        result_micros = 0

        if result.result_end_time.seconds:
            result_seconds = result.result_end_time.seconds

        if result.result_end_time.microseconds:
            result_micros = result.result_end_time.microseconds

        stream.result_end_time = int((result_seconds * 1000) + (result_micros / 1000))

        corrected_time = (
            stream.result_end_time
            - stream.bridging_offset
            + (STREAMING_LIMIT * stream.restart_counter)
        )

        if result.is_final:
            # sys.stdout.write("FINAL RESULT @ ")
            # sys.stdout.write(str(corrected_time / 1000) + ": " + transcript + "\n")

            handle_communication(transcript=transcript)

            stream.is_final_end_time = get_current_time()
            # stream.is_final_end_time = stream.result_end_time
            stream.last_transcript_was_final = True
            stream.start_time = get_current_time()
            # is_processing = False
            responses = []
            break
    else:
        sys.stdout.write("INTERIM RESULT @ ")
        sys.stdout.write(str(corrected_time / 1000) + ": " + transcript + "\r")

        stream.last_transcript_was_final = False


def main():
    client = speech.SpeechClient()
    config = speech.RecognitionConfig(
        encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
        sample_rate_hertz=SAMPLE_RATE,
        # language_code="ml-IN",
        language_code="en-US",
        # language_codes=["en-US", "ml-IN"],
        max_alternatives=2,
    )

    streaming_config = speech.StreamingRecognitionConfig(
        config=config, interim_results=True
    )

    while True:
        mic_manager = ResumableMicrophoneStream(SAMPLE_RATE, CHUNK_SIZE)
        sys.stdout.write("=====================================================\n")

        with mic_manager as stream:
            while not stream.closed:
                sys.stdout.write(
                    "\n"
                    + str(STREAMING_LIMIT * stream.restart_counter)
                    # + ": NEW REQUEST\n"
                )

                stream.audio_input = []
                audio_generator = stream.generator()

                requests = (
                    speech.StreamingRecognizeRequest(audio_content=content)
                    for content in audio_generator
                )

                responses = client.streaming_recognize(streaming_config, requests)

                listen_print_loop(responses, stream)

                stream.closed = True


if __name__ == "__main__":
    run_in_thread(main, start_message="Starting main thread")
    # run_in_thread(capture_screenshots_periodically,2, start_message="Starting screenshot thread")
    while True:
        # print("running")
        sleep(5)
