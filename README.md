# Faceless Shorts Generator

A Google Colab notebook that turns a topic into a vertical (1080×1920) short video with a narrated script, word-by-word captions, slowly zooming backgrounds, optional black-and-white portraits, a call-to-action card and background music. Built for the dark, Stoic-philosophy "faceless" style.

> Add a demo GIF or screenshots here, for example `docs/demo.gif`.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/wilberzoza/faceless-shorts/blob/main/faceless_shorts.ipynb)
[![Check](https://github.com/wilberzoza/faceless-shorts/actions/workflows/check.yml/badge.svg)](https://github.com/wilberzoza/faceless-shorts/actions/workflows/check.yml)

## What it does

1. **Script:** Gemini writes a hook-first script to a target length and picks keywords to highlight. It retries if the script is too short.
2. **Voiceover:** Gemini text-to-speech (steerable style), with an `edge-tts` fallback, plus bass and light echo via ffmpeg.
3. **Word timings:** Whisper times every word so captions pop in as they are spoken.
4. **Visuals:** your images become slow zoom clips; optional cut-out portrait(s); captions with colored keywords; a "Follow" CTA card at the end. Optionally, Gemini can generate scene images that appear while the matching part of the script is spoken.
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
| 6b | AI scene images (optional) | `/content/ai/`, `ai_scenes.json` |
| 6c | Image library: setup, Met auto-fill, review, pick (optional) | `/content/lib_scenes/`, `ai_scenes.json` |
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

## AI scene images (optional)

Set `AI_IMAGES = True` in the AI cell (step 6b) to have Gemini write a prompt for each part of the script and generate the images. The render shows each image while that part is spoken.

- Image generation through the API appears to require a paid Gemini plan. Check Google's current pricing page; each image costs money, so keep `IMAGE_COUNT` small.
- Model names change. If you get a 404, the cell prints the image-capable models your key can see; set `IMAGE_MODEL` to one of them.
- Images are generated in a fixed dark statue/painting style (`STYLE`). Edit it to change the look.
- To go back to your uploaded backgrounds, run the cell with `AI_IMAGES = False`.
- Check your platform's rules for labeling AI-generated content, and the terms for the model you use.

## Image library (optional, free)

Instead of paying per generated image, keep your own themed images in Google Drive and reuse them.

1. **Setup cell (6c):** mounts Drive and creates one folder per theme (`betrayal`, `power`, `silence`, `patience`, `fear`, `discipline`, `loneliness`, `wisdom`; edit `THEMES` to change them). Set `ADD_TO_THEME = "betrayal"` and run it to upload images into that theme. Aim for 6-10 images per theme.
2. **Pick cell (6c):** set `USE_LIBRARY = True`. Gemini splits the script into scenes and chooses a theme for each; the cell picks images without repeating them where possible and writes the same scene file the AI cell uses, so the render matches them to the script.

**Auto-fill from The Met:** a cell searches The Met Museum's open-access API (no key needed) with theme keywords, keeps only public-domain images from art departments, skips tiny and landscape images, and saves them into your theme folders with a `_sources.json` credit file. A review cell shows numbered contact sheets so you can delete weak matches. Results are mixed (the Met is mostly Western art), so mix them with your own AI-generated images. Check each object's rights, and note this is untested against the live API at the time of writing, so report any failures.

**Auto-fill from Pexels (optional):** a second filler cell searches Pexels for dark, moody portrait photos per theme using a free API key (secret `PEXELS_API_KEY`). It saves photographer credits in `_sources.json`. Pexels asks API users to link to Pexels and credit photographers, so check their terms before posting.

**AI Studio prompt pack:** `docs/ai_studio_prompts.md` has a style line and 5 subjects per theme for generating a matching set of images by hand. Upload them with `ADD_AS = "ai"`.

**Sources and mixing:** files are tagged by source in their names (`met_`, `pexels_`, `ai_`, or manual). By default the pick cell mixes all sources within a theme, which gives more variety. Set `ALLOWED_SOURCES = ["ai", "met"]` (for example) to use only some sources for a video.

It matches mood, not exact scenes. Use either the library cell or the AI image cell (6b) for a given video. Use images you have the rights to use, and check platform rules on labeling AI-generated content.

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

- Tagging images with keywords for finer scene matching
- Name labels under portraits in versus mode
- Other languages
