---
name: 3d-design-cad-spatial-web
version: "1.0.0"
description: >-
  Engineer precision parametric CAD models (build123d, CadQuery, OpenSCAD,
  manifold-3d WASM CSG), Blender MCP scene pipelines, Nano Banana 3 depth/normal
  perception maps, optimized glTF/GLB assets (Draco/Meshopt), and leak-free
  Three.js / WebGPURenderer / TSL spatial web applications.
---

# 3D Design, Parametric CAD & Spatial Web (`Three.js` / `WebGPU`)

Separate **engineering-grade parametric solids** (exact millimeter tolerances, watertight CSG for 3D printing/CNC) from **artistic 3D & real-time WebGL/WebGPU visualization**.

## 1. Coordinate Systems & Solid Geometry Invariants

- **Lock Coordinate Conventions Explicitly:**
  - **Manufacturing / Parametric CAD / Slicers:** `Z-Up`, units in **`mm`**, build plate at `Z = 0` (`Z >= 0`). Set `THREE.Object3D.DEFAULT_UP.set(0, 0, 1)` at CAD viewport entrypoints and never silently swap `Y` and `Z` inside exporters.
  - **glTF / WebXR / Game Engines:** `Y-Up`, units in **`meters` (`1.0 = 1m`)**. Convert at a single explicit export boundary with unit tests.
- **Watertight Manifold Verification:** Every CSG / boolean solid (`manifold-3d`, `build123d`, `CadQuery`, `OpenSCAD`) must pass programmatic assertions before STL/STEP/3MF export:
  - `status === 0` (no non-manifold edges or self-intersections)
  - `volume > 0` and bounding box within physical machine envelope
  - Minimum wall/strut thickness `>=` target nozzle/structural threshold (e.g. `>= 1.2mm` FDM).

## 2. WASM, Worker & GPU Memory Hygiene (Zero-Leak Law)

- **WASM Heap Scope (`manifold-3d` / OpenCascade):** Intermediate C++/WASM boolean objects are NOT garbage-collected by JS V8. Wrap every operation in a deterministic scope helper (`withManifoldScope`) guaranteeing `.delete()` runs even on exceptions.
- **Worker-Only Heavy Geometry:** Never run CSG booleans, voxelization, contour/skeleton extraction, or mesh decimation on the UI thread. Offload to dedicated Web Workers and transfer `Float32Array` / `Uint32Array` buffers zero-copy via `Transferable` list.
- **Three.js / WebGPU Disposal:** Whenever swapping meshes, textures, or unmounting components, explicitly call `geometry.dispose()`, `material.dispose()`, and `texture.dispose()`. Use `InstancedMesh` for repeated elements and `WebGPURenderer` + **TSL** (Three.js Shading Language) for modern shaders.

## 3. Blender MCP & glTF Asset Pipeline

- **Atomic Blender MCP Mutations:** Prefer typed, undo-safe scene tools over raw destructive `bpy` scripts; keep `BLENDER_MCP_SAFE_MODE=1`; always capture a viewport render + `get_scene_summary` after transforms to visually self-verify scale, origin pivot, and normals before exporting.
- **Mandatory GLB Optimization:** Bake modifiers, prune orphan materials/nodes, and compress web deliverables via `gltf-transform` (`meshopt` or `draco` geometry + `ktx2`/WebP textures) to cut payload sizes by 75-95%.

## 4. AI-to-3D Perception Bridge (`Nano Banana 3`)

Use `gemini-nano-banana-3` (`v1beta`, `mime_type="image/png"`, `thinking_level="high"`) to generate **pixel-aligned monocular metric depth maps, 3D surface normal maps, and clean RGBA cutouts** from concept renders or product photos — feeding directly into heightfield/relief extrusion, lampshades/structural armatures, or PBR material authoring.
