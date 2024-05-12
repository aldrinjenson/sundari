from dotenv import load_dotenv
import os
from pyht import Client, TTSOptions, Format
from pydub import AudioSegment
from pydub.playback import play

load_dotenv()

PLAY_HT_USER_ID = os.getenv("PLAY_HT_USER_ID")
PLAY_HT_SECRET_KEY = os.getenv("PLAY_HT_SECRET_KEY")


client = Client(PLAY_HT_USER_ID, PLAY_HT_SECRET_KEY)

# configure your stream
options = TTSOptions(
    # this voice id can be one of our prebuilt voices or your own voice clone id, refer to the`listVoices()` method for a list of supported voices.
    voice="",
    # you can pass any value between 8000 and 48000, 24000 is default
    sample_rate=44_100,
    # the generated audio encoding, supports 'raw' | 'mp3' | 'wav' | 'ogg' | 'flac' | 'mulaw'
    format=Format.FORMAT_MP3,
    # playback rate of generated speech
    speed=1,
)

# start streaming!
text = "Hey, this is Jennifer from Play. Please hold on a moment, let me just pull up your details real quick."

# must use turbo voice engine for the best latency
for chunk in client.tts(text=text, voice_engine="PlayHT2.0-turbo", options=options):
    # Do whatever you want with the stream, you could save it to a file, stream it in realtime to the browser or app, or to a telephony system
    pass
