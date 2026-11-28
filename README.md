# Faceless Shorts Generator

A Google Colab notebook that turns a topic into a vertical (1080×1920) short video with a narrated script, word-by-word captions, slowly zooming backgrounds, optional black-and-white portraits, a call-to-action card and background music. Built for the dark, Stoic-philosophy "faceless" style.

> Add a demo GIF or screenshots here, for example `docs/demo.gif`.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wilberzoza/faceless-shorts/blob/main/faceless_shorts.ipynb)

## What it does

1. **Script:** Gemini writes a hook-first script to a target length and picks keywords to highlight. It retries if the script is too short.
2. **Voiceover:** Gemini text-to-speech (steerable style), with an `edge-tts` fallback, plus bass and light echo via ffmpeg.
3. **Word timings:** Whisper times every word so captions pop in as they are spoken.
4. **Visuals:** your images become slow zoom clips; optional cut-out portrait(s); captions with colored keywords; a "Follow" CTA card at the end.
5. **Versus mode (optional):** two portraits that crossfade where the second speaker takes over.
6. **Music and export:** mixes quiet background music, then exports a TikTok-friendly MP4.

## Requirements

- A Google account (Colab) and a free [Gemini API key](https://aistudio.google.com)
- Your own background images, optional portraits and a music track (see Assets below)

No local install is needed. Everything runs in Colab.

## Quick start

1. Open the notebook in Colab (badge above).
2. Tap the 🔑 **Secrets** icon, add `GEMINI_API_KEY`, and turn on **Notebook access**.
3. Run the cells top to bottom:

| Step | Cell | Output |
|---|---|---|
| 1 | Install | packages |
| 2 | Settings (edit `TOPIC`) | |
| 3 | Script | `SCRIPT`, `KEYWORDS` |
| 4 | Voiceover | `voice.mp3` |
| 5 | Whisper | `WORDS` |
| 6 | Upload backgrounds and music | `/content/bgs/`, `music.mp3` |
| 7 | Portrait (optional) | `portrait.png` |
| 8 | Render | `short.mp4` |
| 9 | Music mix | `final.mp4` |
| 10 | TikTok export | `tiktok.mp4` |

Do not use "Run all": the upload cells open file pickers.

## Settings you will change most

| Setting | Where | Meaning |
|---|---|---|
| `TOPIC` | Settings cell | What the video is about |
| `TARGET_SECONDS` | Settings cell | Target length; the script is about 3 words per second |
| `VERSUS` | Settings cell | `True` for a two-sided video |
| `GEMINI_VOICE`, `STYLE`, `SPEED` | Voice cell | Narrator voice, delivery and pace |
| `SEG_SECS`, `DIM`, `CAPTION_Y`, `CTA_CARD_TEXT`, `CTA_SECS` | Render cell | Background pace and darkness, caption height, CTA card |
| `PORTRAIT_W`, `PORTRAIT_MAXH`, `PORTRAIT_GRAY` | Render cell | Portrait size and color |
| `MUSIC_VOL` | Music cell | Music loudness |

## Versus mode

1. Set `VERSUS = True` and write both sides into `TOPIC` (for example: "Machiavelli says fear beats love; Marcus Aurelius answers him").
2. Upload the first figure with the portrait cell and the second with the second-portrait cell.
3. The script cell marks the line where the second figure begins. The render finds that word in the voiceover and crossfades the portraits there (falling back to about 55% of the video).
4. Before a normal video, run the second-portrait cell with `CLEAR = True`.

## Troubleshooting

- **`404 NOT_FOUND` for a model:** Google retires model names. Set `MODEL` to `gemini-flash-latest`, or list models your key can use: `for m in client.models.list(): print(m.name)`. The same applies to `TTS_MODEL` in the voice cell.
- **`503 UNAVAILABLE`:** the model is busy. The script cell retries and falls back to a lighter model; otherwise wait a few minutes.
- **`NameError: WORDS is not defined`:** the Colab session restarted. Rerun from the settings cell. Your uploaded files are still there.
- **"Session crashed after using all available RAM":** use **Runtime → Restart session**, then rerun. Automatic portrait cut-out is memory-hungry; upload a transparent PNG instead, and keep to about 5–8 backgrounds.
- **`NameError` for a setting:** run the settings cell first, then the cell that failed.
- **Video not showing in TikTok:** the download lands in your phone's Downloads folder. Save it to the gallery from the Files app.

## Assets and licensing

This repository contains **no images, portraits or music**. Bring your own and make sure you may use them:

- Public-domain art and busts: Wikimedia Commons, The Met Open Access
- Free music: check each track's license (for example Pixabay Music or the YouTube Audio Library)
- Photos of real people are often copyrighted

The code is MIT licensed (see `LICENSE`). Generated media is your responsibility.

## Notes and limitations

- **Fact-check everything.** AI-written scripts can misquote people, invent proverbs or misattribute sayings. Verify quotes before publishing.
- The `edge-tts` fallback uses an unofficial Microsoft service that may change or stop working. Gemini TTS is the supported route, but its preview model names change.
- Captions use English Whisper timings (`language="en"`).
- Disclose AI-generated content where the platform requires it.

## Roadmap ideas

- Per-line background matching to the script
- Name labels under portraits in versus mode
- Other languages
