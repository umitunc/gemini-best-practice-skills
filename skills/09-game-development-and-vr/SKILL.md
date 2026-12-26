---
name: game-development-and-vr
version: "1.0.0"
description: >-
  Architect, prototype, and build 2D, 3D, mobile one-finger, and VR (Meta Quest 3)
  games across Godot 4, Unity, and Three.js/WebGPU, plus real-time interactive
  world prototyping with Genie 4 (models/genie-4). Covers ECS data-oriented design,
  zero-allocation frame loops, shaders, object pooling, and VR 72/90/120 FPS budgets.
---

# Game Development, Interactive Worlds (`Genie 4`) & VR Engineering

Game engines and VR headsets punish generic web-style coding with GC frame spikes, broken asset GUIDs, and motion-sickness-inducing frame drops. Follow strict game-loop and engine architecture laws.

## 1. 60-Second Interactive Look-Dev Prototyping with `Genie 4`

Before spending days modeling 3D greyboxes for a new game atmosphere, mechanic mood, or level biome:
1. Spin up a real-time `models/genie-4` Live Interaction (`v1beta` WebRTC, `1280x720 @ 24fps` + `48kHz` stereo audio, up to `120s`).
2. Seed `world_setup` with a **first-person walking perspective** + optional `16:9` concept `reference_image` (`< 42 KB` raw JPEG over WebRTC DataChannel) + concrete **physical contact Foley** (footsteps on stone/moss, metallic clinks, wind).
3. Walk the space live via `user_action` (`key_w/a/s/d`, `arrow_*`, `space`, `key_e`) and mutate lighting/hazards mid-stream via text steering (`session.send(...)`).
4. **Mandatory Billing Teardown:** Always call `await session.complete()` on exit (`detach()` alone leaves server-side video token billing active!).

## 2. Universal Game Loop & ECS Laws (All Engines)

- **Zero Allocations Inside Frame Loops:** Never instantiate objects, closures, arrays, strings, or vectors (`new Vector3()`, LINQ, ` Instantiate/Destroy`) inside `Update()`, `_process()`, or `requestAnimationFrame`. Pre-allocate scratch structs and enforce **Object Pooling** for projectiles, enemies, audio sources, and VFX particles.
- **Data-Oriented / ECS Purity:** Keep **Components** pure data (POD structs, zero methods) and **Systems** stateless query processors. Never mix OOP inheritance trees into ECS components.
- **Frame-Rate Independence & Determinism:** Multiply continuous motion by `delta` (`dt`); run physics, collision, and gameplay state machines on fixed timesteps (`FixedUpdate` / `_physics_process`).
- **One-Finger & Mobile Game Feel ("Juice"):** Decouple input buffering (coyote time + input grace window `80-120ms`) from hit-stop, screen-shake trauma decay, procedural squash-and-stretch, and pooled spatial pitch-varied SFX (`0.92x - 1.08x`).

## 3. Engine-Specific Guardrails

- **Godot 4:** Enforce 100% static GDScript typing (`var velocity: Vector2 = Vector2.ZERO`, `-> void`), past-tense typed signals (`signal shield_broken(remaining: int)`), `@onready` cached node refs (never `get_node()` per frame), and `Resource` data assets.
- **Unity:** Never delete, rename, or move assets outside `.meta` GUID pairing; store tuning parameters in `ScriptableObject` assets (never hardcoded MonoBehaviour magic numbers); cache `GetComponent<T>()` in `Awake()`.
- **Shaders (URP / Godot Forward+ / WebGPU TSL):** Declare explicit target pipeline upfront, specify mobile/VR precision (`mediump` / `half`), and avoid dynamic branching or dependent texture reads inside fragment shaders.

## 4. VR / Meta Quest 3 Comfort & Performance Discipline

- **Hard Frame Budget:** Stereoscopic rendering draws twice per frame — lock **72 / 90 / 120 FPS** (`< 11.1ms` at 90Hz). Use Single-Pass Instanced rendering, GPU instancing, baked lightmaps/light probes, compressed ASTC textures, and zero full-screen post-processing blits.
- **XR Comfort & Input:** Use action-based XR Interaction Toolkit / OpenXR bindings (never legacy `Input.GetKey`), world-space diegetic UI at `1.2m - 2.5m` depth (never HUD glued to camera), snap-turn / comfort vignette options, and physics-hand collision smoothing.
