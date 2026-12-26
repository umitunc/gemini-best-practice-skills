---
name: voice-synthesis-cloning-live-av
version: "1.0.0"
description: >-
  Build studio voiceovers, custom/replicated voices, local RVC vocal timbre
  pipelines, 8-hour diarized transcriptions, and real-time WebRTC conversational
  voice/video apps using Gemini 3.8 TTS, Gemini Transcribe 1, Gemini Live 1,
  Gemini Live Duplex 1, and Gemini 4 Live Translate.
---

# Voice Synthesis, Local Vocal Cloning & Real-Time Live AV

## 1. Expressive TTS & Custom Voice Architecture (`gemini-3.8-flash-tts`)

`gemini-3.8-flash-tts` (and high-volume `-lite-tts`) treats `text` **strictly as a verbatim script** — putting `"Say excitedly:"`, Markdown headers, or `[whispering]` inside `text` causes the model to speak them aloud! Always separate the 3 layers:

1. **Voice Identity (Who the speaker is):**
   - Prefer studio prebuilts first (`Kore`, `Puck`, `Charon`, `Aoede`, `Fenrir`, `Algenib`, `Gacrux`, `Sulafat`, `Enceladus` or 2,000+ catalog via `voices list`).
   - Reserve `voices create --store` (`prompted` Voice Design, `base_voice` Remixing, or `replicated` audio) for recurring brand/character voices (200-voice project cap).
2. **Turn Delivery (`--style` / `speech_metadata.style`):** Short acting/emotion cues (`"warm, measured pace"` or `"urgent, hushed"`). Keep age/gender/accent out of `style` to prevent voice drift.
3. **Inline Point Vocalizations (`<...>`):** Use English angle-bracket vocal tags only: `<short pause>`, `<long pause>`, `<breath>`, `<sigh>`, `<laugh>`, `<chuckle>`, `<gasp>`, `<throat-clearing>`. Never use SSML `<break>` or sound-effect tags like `<applause>`.
4. **Two-Speaker Dialogue (`--multi-speaker`):** Pair two prebuilt voices (`Alice=Kore,Bob=Puck`) using exact `Alice [excited]: ...` line headers; synthesize custom `voice_<id>` dialogues as separate single-speaker turns and stitch in `FFmpeg`.
5. **Automated QA Loop:** Verify batch voiceovers via `gemini-transcribe-1` to catch skipped or misread words automatically.

## 2. Hybrid Local Vocal Pipeline (TTS / Guide -> Local RVC -> Master)

For singing vocals or ultra-specific local artist voice models (with explicit consent):
1. Generate expressive guide cadence via `gemini-3.8-flash-tts` (24 kHz WAV) or isolate a vocal stem via local `Demucs` (`htdemucs_ft`).
2. Run local **RVC / Applio** inference (`rmvpe` pitch extraction, `index_rate 0.5-0.75`, `protect 0.33` for consonants) on lossless WAV.
3. Apply local de-esser (`6-9 kHz`), breath gating, subtle plate reverb, and `-16/-14 LUFS` normalization.

## 3. Long-Form Transcription (`gemini-transcribe-1`, `v1beta`)

- Supports up to **8 hours** per audio request (`background=True` + polling for `1-8h`; chunk to `<=15 min` **only** when speaker diarization is enabled, up to 8 speakers).
- Pass domain terms in `custom_vocabulary` (up to 1,000 terms); remember `word_info` indices are **UTF-8 byte offsets**.

## 4. Real-Time Conversational Voice & Vision (`gemini-live-1` & `gemini-live-duplex-1`)

- **Default Surface:** Live Interactions API (`v1beta`, `store=False`) over **Browser WebRTC** authenticated via backend-minted ephemeral `auth_tokens/...` (**never** ship `GEMINI_API_KEY` to browsers).
- **Casing Trap:** `thinking_level` is **lowercase** (`"minimal"`, `"low"`, `"medium"`, `"high"`) on Live Interactions (`"minimal"` rejected on Duplex 1), and **UPPERCASE** on `BidiGenerateContent` WebSockets (`1007` close on mismatch). `speech_config` on Live Interactions **must be an array** `[{"voice": "Fola", "language": "en-US"}]`.
- **Duplex 1 Rules:** Stop/remove the video track to end video billing (never `track.enabled = false`), stream zero-PCM (`0x00`) every `100-500ms` on raw WebSockets, render a 3-row Rolling Captions UI, and call `session.complete()` on exit. Use `gemini-4-live-translate` for `<2s` 70+ language speech-to-speech translation.
