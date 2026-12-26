---
name: remotion-reels-broadcast-storytelling
version: "1.1.0"
description: >-
  Engineer high-retention 9:16 vertical tech Reels/Shorts in Remotion with an
  anti-slide-deck craft floor, 1.3-second in-media-res hooks, 2-second pattern
  interrupts, open-loop storytelling, dynamic CameraRig physics, and 2D
  animated mascot hosts with 30fps RMS audio-synced motion/lip-sync.
---

# Remotion 9:16 Broadcast Storytelling & Animated Host Architecture

Sterile UI dashboard slides lose vertical-video viewers in under 2 seconds. Treat every Remotion Reels/Shorts production as a **live animated broadcast**, not a PowerPoint deck.

## 1. Anti-Slide-Deck Law (Broadcast Craft Floor)

- **Ban Static Card Decks:** Never ship a video composed solely of centered glass boxes, static SVG flowcharts, or wall-of-text paragraphs.
- **Layered Broadcast Stack:** Compose every scene with 4 distinct depth layers:
  1. Moving atmospheric backdrop (studio key-art with continuous drift/parallax, never flat black).
  2. Animated diagram / visual metaphor / physical prop that reacts to the narration.
  3. **Living 2D Animated Host / Mascot** anchored cleanly inside safe margins, reacting emotionally (`shocked`, `explaining`, `pointing`, `celebrate`).
  4. High-contrast word-by-word kinetic captions highlighting technical keywords.

## 2. The 1.3-Second In-Media-Res Hook (5 Proven Archetypes)

Skip intros, logos-only openers, and textbook *"What is X?"* titles. Start at frame 0 inside tension:

1. **Cognitive Dissonance:** *"Everything you know about X is costing you 10x."*
2. **High-Stakes Scale:** *"100 million vectors in 3 milliseconds — here's the trick."*
3. **A-vs-B Duel:** Crisp side-by-side clash (`$120 vs $9`, `Rust vs C++`, `RTX 5070 vs 3070 Ti`).
4. **Real Engineering Pain:** *"20 ms in staging, total database lockup in prod."*
5. **Visual Curiosity Gap:** A counter-intuitive real-world anomaly (*"Why airplanes fly curved arcs"*).

- **Cover-Frame Safe Rule:** `frame 0` and `1500ms` (`frame 45`) must already show the bold hook headline and hero visual inside the 4:5 center safe-zone (`y: 285–1635`). Never display `0.0` initial counters.

## 3. 2-Second Pattern-Interrupt & Open-Loop Arc (35–55s Sweet Spot)

| Segment | Window | Narrative Job | Mandatory Visual Action |
| :--- | :---: | :--- | :--- |
| **Hook** | `0–3s` | Stop the swipe with tension | Impact shake + `shocked` mascot + bold metric clash |
| **Tension** | `3–15s` | Show why naive approach fails | Smooth zoom-in + animated failure bar/flash |
| **Breakthrough** | `15–38s` | Reveal core engineering insight | `pointing`/`explaining` mascot + Bezier/phased diagram |
| **Payoff + CTA** | `38–52s` | Concrete win + sharp dilemma | `celebrate` mascot + 2-option comment prompt or loop |

- **2-Second Rule:** Never leave any visual frame unchanged for `> 2–3s`. Trigger a micro-event every 60–90 frames (`CameraRig` zoom pulse, whip-pan, mascot pose swap, prop pop-in, or highlight sweep).
- **Sharp Dilemma CTAs:** Replace generic *"Follow for more"* with binary engineering choices (*"A or B? Comment one word"*) or team-share triggers.

## 4. 2D Animated Mascot & 30fps RMS Lip-Sync Rigging

- **Expressive Multi-Pose Kit:** Maintain a consistent waist-up 2D character sprite kit (`shocked`, `explaining`, `pointing`, `celebrate`) as clean transparent RGBA PNGs (chroma-keyed + despilled, zero fringe).
- **Optional Mouth-State Lip-Sync:** Pair each pose with `closed / mid / open` sprites, OR drive lively talk-bounce, micro-tilt, and scale breathing from a precomputed **30fps RMS `audioEnv`** (`0.0–1.0`) array extracted directly from the mastered WAV narration.
- **9:16 Safe-Zone Discipline:** Keep header at `top >= 135px`, side margins `>= 72px`, core stage between `245px` and `1490px` (`bottom: 430px`), and kinetic captions at `bottom >= 260px`. Place the mascot so its shoulders/hands frame the diagram without obscuring key numbers or captions.

## 5. Deterministic Verification & Audio Mastering

1. **Voice & Audio Hygiene:** Master narration + ducked BGM (`0.12–0.16`) + synced SFX to **`-14.0 LUFS / -1.0 dBTP`** (`48 kHz` stereo PCM/AAC).
2. **Pre-Render Visual Hill-Climb QA:** Run `tsc --noEmit`, then render `remotion still` verification frames across Hook (`frame 45`), mid-diagram (`pointing`), tension (`shocked`), and Outro. Inspect every PNG visually for text clipping, safe-zone collisions, chroma fringe, and contrast before full `.mp4` render.
3. **Preview-First Gate:** Serve live preview via `remotion studio` and confirm approval before long final `.mp4` encoding.
