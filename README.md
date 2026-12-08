# Sundari

**A real-time, screen-aware Malayalam-speaking AI voice agent.** It listens to you, sees what's on your screen, thinks, and talks back — out loud.

> Launched **May 12, 2024** as (what I believe was) the world's first Malayalam-speaking AI voice agent. It started life as a playful "AI girlfriend" demo and turned into my most-engaged tweet ever:
> https://x.com/aldrinjenson/status/1789761343202967666

## Demos

<a href="https://x.com/aldrinjenson/status/1789761343202967666"><img src="docs/launch-demo-poster.jpg" alt="Sundari launch demo: click to watch on X" width="600"></a>

▶ **[Launch demo (50s, May 12 2024)](https://x.com/aldrinjenson/status/1789761343202967666)**: a spoken conversation in Malayalam. Turn the sound on.

[![Sundari as a maths tutor: it watches the screen and talks through a trigonometry problem instead of giving the answer](docs/screen-tutor.gif)](https://x.com/aldrinjenson/status/1795982887772139714)

▶ **[Screen-aware tutor (2m, May 30 2024)](https://x.com/aldrinjenson/status/1795982887772139714)**: my take on Sal Khan's GPT-4o tutoring demo, built on this repo's screen-capture loop and without GPT-4o. It looks at the problem on screen and nudges you toward the answer.

▶ **[GPT-4o vision demo, replicated (1m36s, May 19 2024)](https://x.com/aldrinjenson/status/1792329689748648167)**: the same idea with a live webcam. An image-captioning model keeps describing what the camera sees, and those descriptions are passed to the LLM as running state, so it can answer questions about the scene.

## The story

I wanted to see how far you could push a fully conversational AI agent that runs on your own machine and actually *understands its context* — not just what you say, but what you're looking at. Malayalam (my mother tongue) felt like the right way to make it personal, and at the time I couldn't find anything else doing live Malayalam voice conversation. So I built Sundari over a weekend, posted a demo, and it took off.

This repo is that build, warts and all.

## What it does

- **Listens** to your microphone and transcribes speech in real time (streaming ASR).
- **Watches** your screen — periodically grabs screenshots and describes them with a vision model, so the agent knows what you're working on (it was tuned to help with math problems on screen, nudging you toward the answer instead of just handing it over).
- **Thinks** with a pluggable LLM backend (Gemini / OpenAI / Groq).
- **Talks back** with text-to-speech (ElevenLabs / PlayHT / Google Cloud TTS).

It runs as a couple of background threads: one streaming the mic into ASR, another periodically capturing and describing the screen, with the LLM stitching the two together into a reply.

## Architecture

```
  Microphone ──► Streaming ASR (Google Speech) ──┐
                                                  ├──► LLM (Gemini / OpenAI / Groq) ──► TTS (ElevenLabs / PlayHT / Google) ──► Speaker
  Screen ──► Screenshot capture ──► Vision (Gemini) ──┘
```

- **ASR** — `src/asr.py`, `sundari.py`: a resumable Google Cloud streaming microphone recognizer.
- **Vision** — `src/vision.py`, `src/record/screen_record.py`: periodic screen capture (skips sensitive apps like Slack/Zoom/WhatsApp), perceptual-hash dedup so identical frames aren't re-described, then a Gemini vision call to describe each frame.
- **LLM** — `src/llm.py` dispatches to one of the providers in `src/llms/` (`gemini_llm.py`, `openai_llm.py`, `grok_llm.py`). Swap the `model=` argument to change brains.
- **TTS** — `src/tts.py` (Google Cloud), `src/eleven_tts.py` (ElevenLabs), `src/playht_tts.py` (PlayHT). Pluggable speech engines.
- **Server** — `server.py`: a small Flask app + `templates/index.html` for streaming webcam/screen frames in from the browser and getting them described.

The model providers are deliberately pluggable — pick whichever ASR/LLM/TTS combo you have keys for.

## Tech stack

- **Python**
- **Google Cloud** Speech-to-Text & Text-to-Speech, `google-generativeai` (Gemini)
- **OpenAI** (GPT-4o) and **Groq** (Llama 3) as alternate LLMs
- **ElevenLabs** / **PlayHT** for premium voices
- **PyAudio** for live mic capture, **Pillow** + **imagehash** for screen capture & dedup, **OpenCV**
- **Flask** for the browser streaming endpoint

See `requirements.txt` for the full list.

## Run it

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   You'll also need `python-dotenv`, `pyht`/`pydub` (for the PlayHT path), and `groq` if you use those providers.

2. **Set up your keys.** Sundari reads everything from the environment — put your keys in a `.env` file (it's gitignored). The env vars the code actually looks for:

   ```env
   # LLM / vision
   GEMINI_API_KEY=...      # used by src/vision.py
   GOOGLE_API_KEY=...      # used by src/llms/gemini_llm.py
   OPENAI_API_KEY=...      # optional, if model="openai"
   GROQ_API_KEY=...        # optional, if model="grok"

   # TTS (optional, depending on engine)
   ELEVEN_API_KEY=...
   PLAY_HT_USER_ID=...
   PLAY_HT_SECRET_KEY=...
   ```

   For Google Cloud Speech-to-Text / Text-to-Speech, drop your service-account JSON at `creds.json` in the repo root (also gitignored) — the code points `GOOGLE_APPLICATION_CREDENTIALS` at it.

3. **Run the agent**
   ```bash
   python sundari.py
   ```
   Or run the Flask screen-description server:
   ```bash
   python server.py
   ```

> Tip: language for ASR is configured in `sundari.py` via `language_code` (e.g. `ml-IN` for Malayalam, `en-US` for English).

## Honest note

This was a fast 2024 weekend build — a proof-of-concept, not a polished product. You'll find commented-out experiments (translation pipelines, alternate TTS engines, screenshot-cropping hardcoded to a specific monitor layout), and the wiring is opinionated toward how I had it running on my machine. It's published as-is because the idea — a screen-aware, real-time, Malayalam-speaking voice agent — still holds up, and people kept asking to see the code.

Built by [Aldrin Jenson](https://aldrinjenson.com).
