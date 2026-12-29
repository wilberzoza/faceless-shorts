# Changelog

## 2026-12
- Added optional AI scene images (Gemini image models, paid plan needed) matched to the script.
- Added a reusable image library in Google Drive with themed folders, a picker that matches themes to script scenes, and source tags (`met_`, `pexels_`, `ai_`, manual).
- Added free auto-fill cells for the library from The Met open-access collection and from Pexels, plus a review cell to remove weak images.
- Added `docs/ai_studio_prompts.md`, a prompt pack for generating matching images by hand.
- Improved the README quick start for first-time phone users.
- Added a GitHub Action that checks the notebook (valid JSON, every code cell compiles, no saved outputs) and scans for committed secrets and media files.

## 2026-11
- First release: script (Gemini), voiceover (Gemini TTS with edge-tts fallback), word timings (Whisper), zooming backgrounds, optional portrait and versus mode, word-by-word captions, CTA card, music mix and TikTok export.
