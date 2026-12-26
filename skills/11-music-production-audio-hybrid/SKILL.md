---
name: music-production-audio-hybrid
version: "1.0.0"
description: >-
  Compose, arrange, edit stems, and master studio-quality music combining cloud
  Gemini Lyria 4 (48 kHz WAV, multi-turn timestamp inpainting, stem edits) and
  Lyria 3.5 (image-to-music) with local GPU pipelines (Demucs stem separation,
  ComfyUI audio graphs, FFmpeg lossless routing, and -14 LUFS / -1.0 dBTP mastering).
---

# Music Production & Hybrid Cloud-Local Audio Engineering

Combine `lyria-4`'s composition & multi-turn stem/timestamp editing with local lossless DSP (`Demucs`, `FFmpeg`, `pyloudnorm` / `pedalboard`) for release-ready commercial tracks.

## 1. Cloud Composition & Multi-Turn Editing (`lyria-4` & `lyria-3.5`)

- **Always Pin `v1beta` & Generous Timeout:** `lyria-4` returns `404` on default `v1`. Initialize `genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})`.
- **Request Lossless 48 kHz Stereo WAV for Production:** Default output is MP3; always request uncompressed WAV when feeding downstream stem separation, DAWs, or mastering:
  `response_format={"type": "audio", "mime_type": "audio/wav"}` (`$0.10/song`, ~`45s - 5 min`).
- **Musicological Prompt Precision:** Specify **Genre/Era**, **Exact BPM**, **Musical Key & Scale** (e.g. `118 BPM in F# minor`), **Time Signature** (`4/4`, `6/8`), **Instrumentation & Mix Texture**, and **Section Map** (`[Intro] -> [Verse] -> [Pre-Chorus] -> [Chorus] -> [Bridge] -> [Outro]`).
- **Audio & Image Reference Routing:**
  - `lyria-4` accepts **one purely instrumental WAV/MP3 reference** (`>= 3s`, `<= 5 min`; ~30s style window). **Never upload singing, speech, or humming** to `lyria-4` (triggers `PROHIBITED_CONTENT`).
  - `lyria-4` rejects image inputs (`400`). Route **image-to-music** mood scoring to `lyria-3.5` (full-length 44.1 kHz) or `lyria-3-clip-preview` (30s loops).
  - Note: `lyria-realtime-exp` (Live Music API) is retired; use `lyria-4` stateful turns instead.
- **Multi-Turn Surgical Inpainting & Single-Stem Edits:** Keep `store=True` (default) and pass `previous_interaction_id=turn1.id` to edit vocal lyrics, extend (outpaint), replace a single stem, or inpaint a specific time range:
  - *"Between 0:42 and 0:58, replace the synth lead with a warm jazz saxophone solo while keeping drums, bass, and vocals identical."*

## 2. Local GPU Hybrid Studio Pipeline (Zero-Artifact Chain)

1. **Lossless Intermediate Law:** Pass **24-bit / 48 kHz PCM WAV** (`pcm_s24le`) across every local step. Never bounce intermediate MP3s before stem separation or vocal conversion (MP3 phase/hf loss creates metallic artifacts).
2. **Local Stem Isolation (`Demucs`):** Split mixed WAVs locally via `demucs -n htdemucs_ft --int24 track.wav` into isolated `vocals.wav`, `drums.wav`, `bass.wav`, and `other.wav`. Queue GPU jobs sequentially if ComfyUI/RVC share VRAM.
3. **MIDI & Harmony Extraction:** Convert isolated melodic stems to editable MIDI notes for DAW layering (`basic-pitch` or DAW audio-to-MIDI).
4. **Release Mastering & Streaming Loudness (`-14 LUFS` / `-1.0 dBTP`):**
   - High-pass non-bass stems (`30-80 Hz`), tame harsh `2.5-4.5 kHz` AI resonances with surgical dynamic EQ, and verify mono low-end compatibility (`< 120 Hz`).
   - Normalize integrated loudness to **`-14.0 LUFS`** (Spotify / YouTube / Tidal) or **`-16.0 LUFS`** (Apple Music / Podcasts) with a strict **`-1.0 dBTP` True Peak ceiling** using [scripts/audio_master_lufs.py](./scripts/audio_master_lufs.py).
