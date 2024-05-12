import os
from google.cloud import texttospeech_v1beta1


os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "creds.json"


def synthesize_speech(txt):
    client = texttospeech_v1beta1.TextToSpeechClient()

    inp = texttospeech_v1beta1.SynthesisInput()
    inp.text = txt

    voice = texttospeech_v1beta1.VoiceSelectionParams()
    voice.language_code = "ml-IN"

    audio_config = texttospeech_v1beta1.AudioConfig()
    audio_config.audio_encoding = "ALAW"

    request = texttospeech_v1beta1.SynthesizeSpeechRequest(
        input=inp,
        voice=voice,
        audio_config=audio_config,
    )

    # Make the request
    response = client.synthesize_speech(request=request)

    audio_content = response.audio_content

    temp_output_file_name = "output.wav"
    with open(temp_output_file_name, "wb") as out:
        out.write(audio_content)

    return temp_output_file_name
