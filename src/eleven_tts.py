import os
from elevenlabs.client import ElevenLabs
from elevenlabs import stream

client = ElevenLabs(api_key=os.getenv("ELEVEN_API_KEY"))

audio_stream = client.generate(
    text="This is a... streaming voice!!", stream=True, voice="lRIoUJ8w9TWkkQ1CX5cz"
)

stream(audio_stream)
