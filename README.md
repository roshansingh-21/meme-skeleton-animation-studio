# Meme Skeleton • Animated Shorts Studio
**Turn an original idea into a short animated story or connected film: drawn 2D characters, detailed 3D worlds, real camera movement and synchronized narration.**

You don't need to know how to code. Open this folder in an AI coding agent (Codex, Claude Code, or Antigravity) that can access files, use a terminal and run Blender. The agent builds and renders the animation from code, not a paid video generator.

## Start here
0. Your agent needs a writable workspace and a terminal with Blender and FFmpeg. A chat-only assistant can plan and produce art but cannot promise a rendered MP4. Ask it to check first, without large attachments or reinstalling tools.
1. On GitHub, select **Code → Download ZIP**, then unzip. Or ask your coding agent to clone this repository.
2. Open the folder in your agent. Paste this once:

> Read AGENTS.md and SKILL.md in this folder. Start the guided studio setup for my video. Ask me one simple question at a time, suggest the best option and let me choose. Use any topic, script, references or voiceover I already gave you. Manage the technical work yourself and show real playable previews before the final render.

3. Pick your audience, language, format, topic, approximate length, and voice/caption preferences. You will see simple choices with a ⭐ recommended option. Reply with a number, your own choice, **next** to accept the recommendation, or **back** to change a decision. Already have a script or recording? The studio skips questions you've answered.
4. Review the brief, then approve the script, character designs and playable motion preview before the final video. You can attach authorized reference clips or start from the established studio style.

Prefer your own audio? Attach an MP3/WAV, or an accessible cloud link. Ask for generated narration if your agent supports a free, authorized method. No paid service is required by the starter. Choose English, Hindi or another supported language, and whether you want captions burned in, separate subtitles, or clean visuals.

### What you get
- A clear workflow from topic and script through optional captions in your selected language, sound design, visual QA and publication-ready files.
- A small original Blender starter, reusable camera, 2D actor and geometry functions, contact/timing validation, render assembly and pixel diagnostics.
- References and appropriately licensed assets, with a documented source policy.
- Series continuity, physical rig/contact and prop checks, practical lighting/material rules, sound design and efficient targeted revisions.
- A runnable, original sample. It is a functional starting point, not a claim of matching professional animation in one try.

### For the agent / technical users
Start with [SKILL.md](SKILL.md). The technical entry point is `python studio.py doctor`, then `python studio.py demo`. See [engine guide](engine/README.md). Blender 3.4+ (4.x preferred), Python 3.10+ and FFmpeg/ffprobe available on the rendering host; CPU rendering is supported but may be slow. Agents on restricted cloud workspaces may need a local render host or a file transfer. Never silently claim a render ran if it didn't.

Choose your format before production: **9:16 portrait (1080×1920)** for Shorts/Reels or **16:9 landscape (1920×1080)** for a widescreen film, normally 30 fps with H.264/AAC. For episodic stories, the agent can keep native episode masters and create a seamless combined film. Drafts are intentionally lower resolution. The 2-second smoke and bundled six-second scene are technical diagnostics only, not art references. For a real first-user preview, follow the [client-portable six-second demo brief](examples/DEMO-BRIEF.md): author fresh art, rig, environment and motion, then compare the actual rendered output to authorized references before delivery. Audio is optional for this test.

Inspired by the production approach of [Ricks Clips](https://www.youtube.com/channel/UC_VeFWlNnRIg558hAeIpJ4w); no affiliation. All original stories and designs must be your own. See [reference and asset notes](resources/REFERENCES.md).
