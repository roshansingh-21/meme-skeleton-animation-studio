# Running the original starter
From the repository root, the agent can use:
```bash
python studio.py doctor
python studio.py smoke --out out/lever-sparse --step 15
python studio.py demo --out out/coffee-motion
python studio.py inspect out/coffee-motion/preview.mp4
```
The smoke command samples four technical images; the demo renders 180 consecutive frames in six seconds. The source includes the original workshop smoke and commuter vignette, not a renderer of arbitrary script text. An AI coding agent adapts it by writing a new Blender script and a matching JSON plan. Use `python studio.py render --scene YOUR_SCENE.py --plan YOUR_PLAN.json --out out/your-proof --size 540x960 --samples 12`; for landscape use `--size 960x540`; after approval switch the output folder and size to 1080x1920 or 1920x1080 to match the chosen native aspect. Reframe cameras for the aspect; do not crop the master. The starter plan supports up to 180 seconds per scene/chunk; compose longer films from verified chunks using the [series guide](../workflow/SERIES.md). Rendering time depends on host and scene. The driver expects scene CLI arguments after `--`: plan path, output path, width, height, frame step, samples. It must output files frame_0000.png (zero-based) and complete state.json with one object per frame. Each frame must include a nonempty checks object of named boolean predicates computed from actual scene geometry (e.g. {"checks":{"left_foot_planted":true,"grip_aligned":true}}); the workshop sample additionally supports explicit grip and crate measurements. Missing or false predicates fail the render. Never manufacture a passing value.
- timeline.py: validate contiguous story beats, sample continuous camera keys, solve planar two-segment arms.
- blender_scene.py: reusable lit surfaces, geometric objects, planar shapes and ink joins, camera and lighting.
- coffee_demo.py: authored six-second street vignette (visual motion proof, subject to inspection).
- lever_demo.py: internal smoke authored scene with grounded 2D worker, pivoting beam, crate contact checks and procedural 3D courtyard.
- studio.py: deterministic rendering wrapper, optional user voice mux, inspect real decoded file. Narration alignment, captions, music and custom visual checks are scene-specific work prescribed by the workflow; the sample is silent and no universal audio generator is bundled.
Do not use the demo without modifications as your story. Inspect the actual test frames and adapt camera/character art; source quality is not guaranteed by technical tests alone.

### Narration and captions
Create aligned word JSON: `[{"word":"A","start":0.0,"end":0.1}, ...]` with actual audio timestamps. The user may provide their external VO or the agent can generate free authorized narration; this helper does not call paid APIs. Optional original/licensed music and pre-timed FX stems are mixed at conservative initial levels.
```bash
python engine/audio.py --video out/render/preview.mp4 --voice narration.wav --words words.json --music music.wav --fx fx.wav --out out/master.mp4
python studio.py inspect out/master.mp4
```
The voice file is never overwritten. The utility rejects an obvious duration mismatch; the agent must align the actual words and audit SFX/caption placements. Music/FX optional, not arbitrary mandatory. Use `--caption-mode burn` for fixed, native-format caption anchoring (default), `--caption-mode sidecar` for clean pictures plus SRT, or `--caption-mode none` for clean video without subtitle export. Words are required only when exporting captions. Sidecar/none copy the existing video stream, avoiding a picture rerender. Use an installed font for the chosen language, adjust safe zones to the actual platform, and verify actual rendered text. Initial `--music-gain` / `--fx-gain` are configurable; measure and listen to the final mix. Listen to final mix and confirm levels rather than assuming initial volume parameters suit all input audio.

For full-frame visual review of a local (authorized) reference or actual render:
```bash
python engine/review.py INPUT.mp4 out/review --count 12
python engine/review.py INPUT.mp4 out/close-review --times 0.0,0.1,0.2,0.3
```
Compare at matched framing and scale. It retains native full frames; the grid is smaller only for scanning. Numeric diagnostics and image extraction do not certify aesthetics or animate the story.

For an interrupted unchanged demo, rerun the same command with `--resume`. The driver verifies the original scene/plan/engine checksums and settings before resuming. The supplied scenes skip PNGs with valid dimensions and footer, then strict final decode checks the encoded video; extend your own scene to honor `MS_RESUME` or render a new version. Do not resume into a changed project with stale images.

Optional story-time remapping: `action_time([(0,0),(30,30),(60,30),(90,0)], screen_frame, 30)` in timeline.py holds action from screen frames 30–60 and reverses 60–90. Evaluate actors and props consistently from the mapped time; keep camera, narration and captions on screen time. Use only when story direction requires it. The helper validates time keys and does not automatically animate or render anything.

## Select the toolchain for the project, not the other way around

The studio has used the following paths in real productions. The repository bundles its small original Blender/Python starter, not full copies of the other engines or every old project. Use the user's existing working scene/renderer if available; author the scene-specific implementation for a new renderer and prove it on one short shot before replacing anything. Do not install every option.

| Job | Preferred or established tool | When a lighter path is useful |
| --- | --- | --- |
| Shape a new hard-surface prop, clock housing, simple furniture or mechanical part | [Sculta](https://github.com/wrong-nebula/sculta), a small procedural modeler, or Blender Python | Sculta for fast editable geometry and GLB exchange; use Blender for organic shape, detailed production materials and cleanup. |
| Rig, animate, stage, simulate, light and render rich 3D scenes | [Blender](https://www.blender.org/), Python scene code; tested starter uses CPU Cycles | Try EEVEE only if the installed version and actual graphics backend work; choose samples/quality based on a measured shot. |
| Real-time 3D + layered 2D characters / motion graphics | [Three.js](https://threejs.org/docs/) plus [Remotion](https://www.remotion.dev/docs/three) when using the browser/React workflow | Three.js with a deterministic frame-export driver and FFmpeg can be sufficient for smaller scenes; Remotion is useful for composition, timing and overlays. |
| Custom high-throughput offline 2.5D/3D animation | Python [ModernGL](https://moderngl.readthedocs.io/en/stable/topics/context.html) + NumPy, Pillow and a scene-specific geometry/shader/rig pipeline | Use an EGL/headless context when supported; test actual vendor and renderer, since software OpenGL may be slower than expected. The full private studio renderer is not bundled here. |
| Editing, audio stems, subtitles, mux, export and media QA | [FFmpeg/ffprobe](https://ffmpeg.org/documentation.html) and Python; use existing approved voices | Stream-copy unchanged compatible picture, encode only changed portions when feasible. FFmpeg/NumPy/Pillow suffice for many timeline checks; OpenCV is optional for advanced tracking, shot comparisons and contact sheets. |
| Speech timing, music and effects | User-provided voice, an authorized TTS/ASR tool, original sound generation or project-specific synthesis | Use local [Whisper](https://github.com/openai/whisper) or an appropriate available aligner only if needed; small models/manual verified timing on limited hardware. Preserve approved performance; never fetch copyrighted music. |

The studio's Sculta v0.5.1 experiment made a small hard-surface housing and exported a GLB much faster than starting Blender for that one isolated task. That is not evidence that Sculta replaces Blender animation, physics, fine materials or final cinematography. Use both when they complement each other; no mandatory software switch. For a complex vehicle or building, check the [licensed asset sources and reusable packs](../resources/REFERENCES.md) before spending time on modeling.

### Practical preflight and setup (agent manages this)

Check installed tools first. If missing, choose the smallest supported installation from official sources, pin/test versions in the project, and use a writable virtual environment or local project dependencies rather than reinstalling system tools or using paid APIs. Review exact tool and asset licenses for intended distribution/commercial use. Remotion's [license](https://www.remotion.dev/license) is separate from Three.js; confirm the current terms before use. The Blender starter remains available without a separate video-generator subscription.

```bash
# Only the tools needed for your selected path:
python --version
blender --version
ffmpeg -version
ffprobe -version
python studio.py doctor            # bundled Blender starter only
node --version                     # optional JS/Sculta path
sculta doctor                      # if the native CLI is already installed
```

**Sculta (optional):** use the official [CLI documentation](https://github.com/wrong-nebula/sculta/blob/main/docs/reference/cli.md). For a Node-equipped project, a local pinned npm dependency or official release can be used instead of installing a heavy modeling app. Check the installed version and `doctor` first. Once a scene-specific `part.sculta` exists, test the model:

```bash
sculta lint part.sculta
sculta eval --out part.glb part.sculta
sculta render --out part.png part.sculta
sculta inspect part.glb
```

For an already installed npm CLI, use its documented `npx` equivalent; do not silently download an unpinned package on each render. Import the resulting GLB in Blender or Three.js, then verify units, axis, origin/pivot, part hierarchy, textures, material maps, silhouette and moving pieces. Keep the original modeling script and mesh so rigs can be repaired without remaking the prop.

**Blender**: use the starter and `python studio.py render --scene YOUR_SCENE.py --plan YOUR_PLAN.json --out out/proof --size 960x540 --step 30 --samples 6` for a sparse landscape diagnostic, or substitute `540x960` for portrait. Check actual frames; a sparse output is not a video. Select a full-frame motion proof next. When using Cycles/EEVEE, benchmark scene-relevant quality, rather than assuming GPU or claiming one preset fits every system. Blender is always useful for complex mesh cleanup, materials, lights, camera and rigs. See [Blender docs](https://docs.blender.org/manual/en/latest/).

**Three.js/Remotion:** take the user's existing JS project if it is already working. Use its lockfile, load original GLB assets, textures, and deterministic scene state. For a new project, follow the official [Three.js installation guide](https://threejs.org/manual/#en/installation) and [Remotion Three.js guide](https://www.remotion.dev/docs/three). Animate from frame number, not wall-clock; set `Composition` width/height/FPS to the user's chosen native format and confirm one real frame and continuous motion. Use the project's existing render command or official [Remotion render command](https://www.remotion.dev/docs/render). No real-time playback = no proof of deterministic offline export; inspect actual MP4.

**ModernGL/Python:** a custom scene renderer needs its own meshes, cameras, shaders, skeletal or layered 2D rig, and scene state. Check already installed packages, then optionally install only in a project virtual environment. For headless Linux, a minimal backend test after installing compatible ModernGL/glcontext is:

```python
import moderngl
ctx = moderngl.create_context(standalone=True, backend="egl")
print(ctx.info.get("GL_VENDOR"), ctx.info.get("GL_RENDERER"))
ctx.release()
```

Treat a software renderer such as llvmpipe as CPU rendering. Benchmark a real representative frame and small clip before committing; if EGL isn't available, use the already-working local Blender or browser path instead of reinstall loops. Keep scene-specific source, materials and per-frame state separate from the final video.

**Small or low-memory computer:** start with asset reuse, simpler background geometry, instancing, reasonable map sizes, sparse samples and 6–8 seconds of actual low-resolution motion. Use a single renderer and limited job concurrency. Process full-resolution outputs in verified chunks rather than retaining thousands of raw frames in RAM. Never lower the final agreed resolution without the user's approval. Keep checkpoints, original audio, caption times and editable source. If a laptop/phone only supports planning, hand off the portable files to a capable renderer; don't imply the phone or a chat-only client can run every tool.

**Sound and QA:** when the available environment supports original sound generation (e.g. Sound), use it for original score/SFX; authorized existing audio and original project synthesis are also useful in the established workflow. Keep voice, music, FX, ambience separate, match word/event timing, and preserve exact audio in revisions. Use FFmpeg for actual export, FFprobe and full decode to verify, and review real frame samples and sound. Only claim tools and backends that were actually tested on that host.
