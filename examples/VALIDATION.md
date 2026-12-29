# Validation and limits

## Technical smoke (not a visual benchmark)
On Blender 4.3.2 and FFmpeg 7.1.6 (CPU), the original two-second workshop example rendered 60 frames at 270×480 and 30 fps. Its old MP4 is not bundled. All 60 explicit grip/crate constraints passed; decoding, dimensions and frame count passed. A synthetic audio/caption mux previously decoded with AAC. This is an internal smoke test, never a user-facing visual-quality demo.

## Original six-second coffee scene
The new scene was rendered on a CPU-only host with Blender 4.3.2, Cycles, 360×640, eight samples, 30 fps. All 180 distinct frame positions rendered to H.264; duration exactly 6.000s, no audio, full decode passed. The 180 state records passed the explicit cup/grip and leg-reach predicates. No black frames or low-motion windows were flagged by the scanner. A nine-position contact sheet was visually inspected, including the approach, slip, splash and recovery; denoised review copy also decoded at 180 frames.

**Visual status: technical motion proof only; not premium or reference-matched.** Character silhouette is readable and the camera tracks smoothly, but the walk/recovery needs stronger weight shift, the slip/splash needs clearer causal action, window grain and flat-looking illumination need correction, and expression/pose and environmental depth remain modest. Passing reach predicates does not establish planted feet, good acting, high-detail art or professional quality. The MP4 is intentionally not bundled into the lightweight starter. Do not use it as evidence of reference-level animation.

Run `python -m unittest discover -s tests -v` (eight tests passed in the updated tree); `python studio.py doctor` verified writable output path, bytes, inodes and installed tools. The three optional CC0 asset links resolve to the previous commit (HTTP 200); the helper checks SHA256 before use.

```sh
python studio.py doctor
python studio.py demo --out out/coffee-motion --size 360x640 --samples 8
python studio.py inspect out/coffee-motion/preview.mp4
```

Higher resolution alone will not correct art or animation. First isolate and improve the difficult action range using reference stills, materials and a corrected rig, then render the verified full-duration test. Use native 1080×1920 portrait or 1920×1080 landscape according to the user for an approved production master. If the host cannot finish a render, preserve source, manifest and complete frames; resume only with identical settings and hashes. Never call incomplete footage a finished video.
