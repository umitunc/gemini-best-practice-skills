# Gemini & Antigravity Best Practice Skills (`2026 Constitution`)

<p align="center">
  <img src="./assets/logo.svg" width="112" height="112" alt="Gemini Best Practice Skills Logo" />
</p>

> **TR:** Google **Antigravity** ve **Gemini 4 / Multimodal API** ekosistemini %100 kapasiteyle, minimum token maliyetiyle ve sıfır "AI slop" ile kullanmak için hazırlanmış **Mühendislik & Üretim Anayasası**, **Token-Optimal Model Yönlendiricisi**, **Deterministik Güvenlik Kancaları (`hooks.json`)** ve **17 SemVer Sürümlü Uzmanlık Yeteneği (`SKILL.md`)** kütüphanesi.
>
> **EN:** A complete open-source **Constitution**, **Token-Optimal Model Router**, **Deterministic Safety Hooks**, and **17 SemVer-Versioned Progressive-Disclosure Agent Skills** spanning Software Engineering, Surgical Refactoring, UI/Motion Craft, Game & VR Development, Parametric 3D/CAD, Hybrid Local+Cloud Music & Vocal Production, Generative Cinema, Remotion 9:16 Broadcast Storytelling, Visual Art/Decoupage, Multimodal RAG, and Autonomous Growth Pipelines.

---

## Sistem Mimarisi / System Architecture

```mermaid
flowchart TD
    U["Kullanici Istegi / User Intent"] --> C["AGENTS.md (<60 satir Yalın Anayasa / Lean Constitution)"]
    C --> R["Token & Model Router (Implicit Cache Korumali)"]
    R -->|"Derin Mimari / Guvenlik / Kanit"| M1["Gemini 4 Carbon (High)"]
    R -->|"Uctan Uca Planlama & Kodlama"| M2["Gemini 4 Neon / Orchestrator"]
    R -->|"Paralel Isci & Hizli Uygulama"| M3["Gemini Helium (run_workflow / /swarm)"]
    R -->|"Evet-Hayir / Siniflandirma / 1-10 Rubrik"| M4["gemini-decision-2 (0 Output Token, ~600ms)"]
    R -->|"Gorsel / Video / Dunya / Muzik / Ses"| M5["Nano Banana 3 + Omni 1.2 + Genie 4 + Lyria 4 + TTS 3.8"]
    M5 <-->|"Sifir Maliyetli Yerel GPU Hibrit"| L["Local GPU & CLI: ComfyUI + Real-ESRGAN + Demucs + RVC + FFmpeg + CAD/WASM"]
    M1 & M2 & M3 & M4 & L --> G["Deterministik Kalite & Guvenlik Kapisi (hooks.json + verify_repo.py + Visual Ratchet)"]
```

---

## Neden Bu Repo Var? (The Harness & Progressive Disclosure Principle)

Çoğu geliştirici ve üretici Gemini'yi yalnızca tarayıcı sohbet penceresinde tek seferlik promptlarla kullanarak ekosistemin **%90'ını boşa harcar**. Oysa aynı modeli **Antigravity Harness** içinde yapılandırılmış bir anayasa ile çalıştırdığınızda:

1. **50-60 Satır Anayasa Yasası (`AGENTS.md`):** Binlerce satırlık tek bir sistem dosyası ajanın belleğini bulandırır ve her turda token yakar. Kök `AGENTS.md` yalnızca mimari sınırları, doğrulama komutlarını, model yönlendirmesini ve kırmızı çizgileri tutar (`< 60` satır). Derin prosedürler yalnızca gerektiğinde `skills/*/SKILL.md` içinden yüklenir (**Progressive Disclosure**).
2. **Önbellek Kırma Tuzağından Korunma (`thinking_level` Cache Law):** Gemini 4 ailesinde `thinking_level` prompt önekinde ilk sırada serileştirilir. Sohbet ortasında düşünme seviyesini değiştirmek **%90-95 indirimli örtük önbelleğin (implicit cache) %100'ünü sıfırlar**. Farklı efor gerektiğinde sohbet ayarını değiştirmek yerine alt ajan (`invoke_subagent` / `Orchestrator`) başlatılır.
3. **Sıfır Çıktı Tokenlı Karar Motoru (`gemini-decision-2`):** Binlerce satır veriyi elemek veya UI ekran görüntülerini 1-10 arasında puanlamak için üretken LLM'e JSON yazdırmak yerine `gemini-decision-2` kullanılır (`0` output token, ~600ms gecikme).
4. **Bulut + Yerel GPU Simbiyozu:** Bulutta `Nano Banana 3`, `Omni 1.2 Flash`, `Genie 4`, `Lyria 4` ve `Gemini 3.8 TTS` ile yüksek semantik üretim yapılırken; yerel makinede `ComfyUI`, `Real-ESRGAN`, `Demucs`, `RVC`, `FFmpeg` ve `manifold-3d` WASM ile sıfır token maliyetli sinyal işleme ve toplu üretim yürütülür.

Detaylı kuramsal temel için: **[CONSTITUTION.md](./CONSTITUTION.md)** · Senaryo bazlı Türkçe uygulama rehberi için: **[FIHRIST.md](./FIHRIST.md)**.

---

## Kurulum / Quick Installation (3 Ekosistem Uyumlu)

Bu repo tek bir dizin yapısıyla hem **Antigravity Native Plugin**, hem **Antigravity Workspace (`.agents/skills.json`)**, hem de **evrensel `skills` CLI** standartlarıyla doğrudan çalışır.

### 1. Google Antigravity Global Plugin Olarak Kurulum
```powershell
# Windows (PowerShell)
git clone https://github.com/umitunc/gemini-best-practice-skills.git "$HOME\.gemini\config\plugins\gemini-best-practice-skills"
```
```bash
# macOS / Linux
git clone https://github.com/umitunc/gemini-best-practice-skills.git ~/.gemini/config/plugins/gemini-best-practice-skills
```

### 2. Mevcut Bir Projeye (Workspace) Referans / Kurulum
- Evrensel Skills CLI ile:
  ```bash
  npx skills@latest add umitunc/gemini-best-practice-skills
  ```
- Veya Gemini CLI ile:
  ```bash
  gemini skills install https://github.com/umitunc/gemini-best-practice-skills.git
  ```
- Kişisel global `~/.gemini/GEMINI.md` başlangıç şablonu için: [`templates/GLOBAL_GEMINI_MD_TEMPLATE.md`](./templates/GLOBAL_GEMINI_MD_TEMPLATE.md).

---

## 17 Uzmanlık Yeteneği Fihristi / Categorized Skills Index (`SemVer v1.1.0`)

### I. Anayasa, Token Ekonomisi & Çoklu Ajan Orkestrasyonu
| # | Skill | Odak & Ne Zaman Tetiklenir? |
| :--- | :--- | :--- |
| 01 | [`model-routing-token-economy`](./skills/01-model-routing-and-token-economy/SKILL.md) | `Carbon`, `Neon`, `Helium`, `Orchestrator` seçimi, `thinking_level` önbellek koruma yasası ve yerel/bulut maliyet yönlendirmesi ([Modality Matrix](./skills/01-model-routing-and-token-economy/references/modality-routing-matrix.md)) |
| 02 | [`decision-engine-triage`](./skills/02-decision-engine-and-triage/SKILL.md) | `gemini-decision-2` ile **0 output token** veri eleme ve UI ekran görüntüsü üzerinde **Visual Hill-Climb Ratchet (`v1 -> v3`)** ([`decision_triage.py`](./skills/02-decision-engine-and-triage/scripts/decision_triage.py)) |
| 03 | [`multi-agent-swarm-workflows`](./skills/03-multi-agent-swarm-workflows/SKILL.md) | `invoke_subagent`, bütçe korumalı (`with_budget`) Python `run_workflow`, `/swarm` paralel işçiler ve **Fresh-Eyes Critic** döngüsü |
| 04 | [`constitution-hooks-mcp`](./skills/04-constitution-hooks-mcp/SKILL.md) | `<60` satır `AGENTS.md`, `plugin.json`, `protojson` uyumlu `hooks.json` güvenlik kapıları, Streamable HTTP MCP ve `Firecrawl Local` |

### II. Yazılım Mühendisliği, Refactoring, Mobil/Sunucu & UI İşçiliği
| # | Skill | Odak & Ne Zaman Tetiklenir? |
| :--- | :--- | :--- |
| 05 | [`engineering-spine-plan-to-ship`](./skills/05-engineering-spine-plan-to-ship/SKILL.md) | Vibe-coding karşıtı omurga: `/grill-me` sorgulama -> Dikey `flowchart TD` Spec/PRD -> Dikey dilim ticket'lar -> `<350` satır SOLID/Clean Architecture TDD |
| 06 | [`surgical-refactoring-code-review`](./skills/06-surgical-refactoring-code-review/SKILL.md) | Karakterizasyon testleri, Strangler Fig (ör. PHP/Laravel -> Rust), AST güvenli refactor ve mentor üsluplu titiz PR incelemesi (`🔴 [blocking]`) |
| 07 | [`fullstack-mobile-remote-ops`](./skills/07-fullstack-mobile-remote-ops/SKILL.md) | Laravel/Rust/TS backend, Flutter (`dart-mcp-server`) & Android (`compose-preview`, `adb screencap`/`logcat`) donanım doğrulaması, BOM'suz güvenli SSH yayınlama |
| 08 | [`ui-craft-motion-generative-ui`](./skills/08-ui-craft-motion-generative-ui/SKILL.md) | Anti-slop görsel işçilik (`impeccable` + `uxiGL`), fizik tabanlı `ease-out` animasyonlar (`emilkowalski`), `break-ui` stres testi ve `<agent-embed>` widget'ları |

### III. Oyun Geliştirme, VR/XR & 3B / Parametrik CAD Mühendisliği
| # | Skill | Odak & Ne Zaman Tetiklenir? |
| :--- | :--- | :--- |
| 09 | [`game-development-and-vr`](./skills/09-game-development-and-vr/SKILL.md) | `models/genie-4` ile 60 saniyede oynanabilir 24fps 3B dünya prototipleme, ECS veri-odaklı mimari, sıfır-allocation oyun döngüsü, Godot 4 / Unity / Meta Quest 3 VR (72/90/120 FPS) |
| 10 | [`3d-design-cad-spatial-web`](./skills/10-3d-design-cad-spatial-web/SKILL.md) | Parametrik CAD (`Z-Up mm`, `build123d`, `OpenSCAD`, `manifold-3d` WASM `withManifoldScope`), Blender MCP, `gltf-transform` Draco/Meshopt ve sızıntısız `Three.js` / `WebGPU` (`TSL`) |

### IV. Müzik, Vokal Mühendisliği, Video Prodüksiyonu & Görsel Sanat
| # | Skill | Odak & Ne Zaman Tetiklenir? |
| :--- | :--- | :--- |
| 11 | [`music-production-audio-hybrid`](./skills/11-music-production-audio-hybrid/SKILL.md) | `lyria-4` (`v1beta` 48 kHz WAV, zaman aralığı inpainting, tek-stem düzenleme) + `lyria-3.5` + yerel `Demucs` 24-bit stem ayırma ve `-14 LUFS` / `-1.0 dBTP` mastering ([`audio_master_lufs.py`](./skills/11-music-production-audio-hybrid/scripts/audio_master_lufs.py)) |
| 12 | [`voice-synthesis-cloning-live-av`](./skills/12-voice-synthesis-cloning-live-av/SKILL.md) | `gemini-3.8-flash-tts` (Voice Design/Replication + `<breath>` etiketleri), yerel `RVC` vokal tını hattı, `gemini-transcribe-1` (8 saat) ve WebRTC `gemini-live-1` / `duplex-1` |
| 13 | [`video-production-motion-pipeline`](./skills/13-video-production-motion-pipeline/SKILL.md) | **Locked Keyframe Studio Yöntemi**: `Nano Banana 3` başlangıç karesi -> `gemini-omni-1.2-flash` (4K, R2V, `"Keep everything else the same"` kurgu, 30sn uzatma) + yerel `FFmpeg` |
| 14 | [`visual-art-decoupage-comfyui-hybrid`](./skills/14-visual-art-decoupage-comfyui-hybrid/SKILL.md) | `gemini-nano-banana-3` (`v1beta` doğal RGBA dekupaj, 3-6 katman ayrıştırma, hard-mask, düzenlenebilir katmanlı SVG, 8K, derinlik/normal haritaları) + yerel `ComfyUI` & `Real-ESRGAN` |
| 17 | [`remotion-reels-broadcast-storytelling`](./skills/17-remotion-reels-broadcast-storytelling/SKILL.md) | **Slayt/Dashboard karşıtı 9:16 Remotion yayın standardı (`v1.1.0`)**: `1.3s` in-media-res hook, `2s` ritim kırılımı (`CameraRig`), açık döngü hikâye, 4 pozlu **2D maskot + 30fps RMS lip-sync** ve görsel QA |

### V. Bilgi Mimarisi, Multimodal RAG & Otonom Büyüme
| # | Skill | Odak & Ne Zaman Tetiklenir? |
| :--- | :--- | :--- |
| 15 | [`deep-research-rag-knowledge`](./skills/15-deep-research-rag-knowledge/SKILL.md) | `1M` önbellekli bağlam vs. Managed File Search vs. `gemini-embedding-2` (birleşik multimodal MRL vektörler, tekil chunk kuralı) vs. `deep-research-preview-04-2026` |
| 16 | [`growth-ugc-outreach-automation`](./skills/16-growth-ugc-outreach-automation/SKILL.md) | Zamanlanmış Maps/Web keşfi -> Canlı mobil/masaüstü DOM denetimi -> `gemini-decision-2` sıfır token eleme -> Paralel `/swarm` özel demo/medya üretimi -> Taslak-onay güvenlik kapısı |

---

## Doğrulama / Deterministic Verification

Her değişiklikten sonra anayasa uyumluluğunu (`<=60` satır `AGENTS.md`, sıfır UTF-8 BOM, sıfır sızan anahtar, geçerli JSON manifestoları ve tüm `SKILL.md` frontmatter şemaları) tek komutla doğrulayın:

```bash
python scripts/verify_repo.py
```

## Lisans / License

[MIT](./LICENSE) © 2026 Ümit Tunç
