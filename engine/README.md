# Running the original starter
From the repository root, the agent can use:
```bash
python studio.py doctor
python studio.py demo --out out/lever-sparse --step 15
python studio.py demo --out out/lever-motion
python studio.py inspect out/lever-motion/preview.mp4
```
The first demo samples four images; the second renders 60 consecutive frames. The source itself is the original workshop example, not a renderer of arbitrary script text. An AI coding agent adapts it by writing a new Blender script and a matching JSON plan. Use `python studio.py render --scene YOUR_SCENE.py --plan YOUR_PLAN.json --out out/your-proof --size 540x960 --samples 12`; after approval switch the output folder and size to 1080x1920 with scene-appropriate samples. Rendering time depends on host and scene. The driver expects scene CLI arguments after `--`: plan path, output path, width, height, frame step, samples. It must output files frame_0000.png (zero-based) and complete state.json with one object per frame. Each frame must include a nonempty checks object of named boolean predicates computed from actual scene geometry (e.g. {"checks":{"left_foot_planted":true,"grip_aligned":true}}); the workshop sample additionally supports explicit grip and crate measurements. Missing or false predicates fail the render. Never manufacture a passing value.
- timeline.py: validate contiguous story beats, sample continuous camera keys, solve planar two-segment arms.
- blender_scene.py: reusable lit surfaces, geometric objects, planar shapes and ink joins, camera and lighting.
- lever_demo.py: sample authored scene with grounded 2D worker, pivoting beam, crate contact checks and procedural 3D courtyard.
- studio.py: deterministic rendering wrapper, optional user voice mux, inspect real decoded file. Narration alignment, captions, music and custom visual checks are scene-specific work prescribed by the workflow; the sample is silent and no universal audio generator is bundled.
Do not use the demo without modifications as your story. Inspect the actual test frames and adapt camera/character art; source quality is not guaranteed by technical tests alone.

### Narration and captions
Create aligned word JSON: `[{"word":"A","start":0.0,"end":0.1}, ...]` with actual audio timestamps. The user may provide their external VO or the agent can generate free authorized narration; this helper does not call paid APIs. Optional original/licensed music and pre-timed FX stems are mixed at conservative initial levels.
```bash
python engine/audio.py --video out/render/preview.mp4 --voice narration.wav --words words.json --music music.wav --fx fx.wav --out out/master.mp4
python studio.py inspect out/master.mp4
```
The voice file is never overwritten. The utility rejects an obvious duration mismatch; the agent must align the actual words and audit SFX/caption placements. Music/FX optional, not arbitrary mandatory. It burns accurate word timings into the output with a simple safe-zone style; adjust typography if necessary. Listen to final mix and confirm levels rather than assuming initial volume parameters suit all input audio.

For full-frame visual review of a local (authorized) reference or actual render:
```bash
python engine/review.py INPUT.mp4 out/review --count 12
python engine/review.py INPUT.mp4 out/close-review --times 0.0,0.1,0.2,0.3
```
Compare at matched framing and scale. It retains native full frames; the grid is smaller only for scanning. Numeric diagnostics and image extraction do not certify aesthetics or animate the story.

For an interrupted unchanged demo, rerun the same command with `--resume`. The driver verifies the original scene/plan/engine checksums and settings before resuming. The supplied scene skips PNGs with valid dimensions and footer, then strict final decode checks the encoded video; extend your own scene to honor `MS_RESUME` or render a new version. Do not resume into a changed project with stale images.
