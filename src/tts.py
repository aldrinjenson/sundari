import os
from google.cloud import texttospeech_v1beta1
# from RealtimeTTS import TextToAudioStream, SystemEngine


os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "creds.json"


def google_tts(txt):

    client = texttospeech_v1beta1.TextToSpeechClient()

    inp = texttospeech_v1beta1.SynthesisInput()
    inp.text = txt

    voice = texttospeech_v1beta1.VoiceSelectionParams(
        name="en-GB-Wavenet-A", language_code="en-US"
    )

    audio_config = texttospeech_v1beta1.AudioConfig()
    audio_config.audio_encoding = "ALAW"

    request = texttospeech_v1beta1.SynthesizeSpeechRequest(
        input=inp,
        voice=voice,
        audio_config=audio_config,
    )

    response = client.synthesize_speech(request=request)

    audio_content = response.audio_content

    temp_output_file_name = "output.wav"
    with open(temp_output_file_name, "wb") as out:
        out.write(audio_content)

    return temp_output_file_name


def synthesize_speech(txt):
    # engine = SystemEngine()  # replace with your TTS engine
    # stream = TextToAudioStream(engine)
    # stream.feed(txt)
    # stream.play_async()
    return google_tts(txt)


synthesize_speech("hi there what's up?")
