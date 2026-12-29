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
