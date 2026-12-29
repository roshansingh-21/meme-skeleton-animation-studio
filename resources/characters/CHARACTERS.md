# Character design & animation bible

**Read before Stage 3.** Original expressive, hand-drawn 2D characters inside richly detailed, lit 3D worlds, informed by Ricks Clips. The character is not a generic circle-headed stick figure, a sheet of paper, or a fully 3D humanoid. Learn the principles; never copy an outside creator's individual design.

## Visual examples — inspect the images, not just labels

Original Meme Skeleton production sheets approved for their respective stories. Use them to understand shape language and sheet layout, not as a finished animation benchmark or characters to reuse in unrelated stories.

### A · Worker and neighbor (Floodgate)
![Approved worker and neighbor: face, front, three-quarter, profile, back](Floodgate-approved-cast.png)

Worker: softly uneven head, expressive brows, distinct hair and helmet, stitched overalls and narrow ink limbs. Neighbor: longer, gently squared jaw, different hair, moustache and coat. Back and side preserve silhouette and clothing. Do not rotate an unmodified front face on a flat rectangle.

### B · Distinct human cast (1966)
![Approved human cast V02: expressions and turnaround](Approved-humans-V02.jpg)

Face silhouettes, hairlines, profile nose, brows and mouth vary: copper-haired civilian, broad-faced moustached sergeant, longer-faced detective with glasses. Near/far limbs and prop grip still require real-motion tests: approval of an image does not certify the rig.

### C · Animal anatomy (adult collie)
![Approved collie V02: front, three-quarter, side, back and expressions](Approved-collie-V02.jpg)

Separate shoulder/hip masses, chest and neck ruff, tapered snout, uneven ear tips, tail, four distinct legs and paws. Collar follows neck; ring stays connected. Keep size, fur pattern and shape consistent in turns, gait and lifting.

For the primary style reference, use the authorized REF-1–6 ZIP linked in [REFERENCES.md](../REFERENCES.md). It includes six videos and 72 extracted frames; select matched-scale close-ups, full bodies, three-quarter turns and action poses, then compare rendered crops and full frames. Only study source media you can lawfully access. Do not incorporate third-party footage, music, scripts or character designs. If inaccessible, request references instead of guessing.

## 1. Human shape language

- **Head:** deliberately shaped, slightly asymmetric rounded contour with temples, cheeks, jaw, chin and hairline. Vary width/taper by age, role and personality. Do not use a perfect mathematical circle or a generic oval as the final face. A rounded face can work if organically drawn; no universal stamp. Maintain head proportions across views.
- **Face:** expression through ink brows, distinctive eyes/lids, gaze and simple mouth (neutral, grin, frown, open surprise, closed blink). Profile has a deliberate nose/chin/cheek; no drifting eyes, floating glasses or front features pasted on a side. Hair and accessories consistently wrap the head. Mouth/lids follow the emotional beat, not random loops.
- **Body:** compact illustrated torso, sloped/rounded shoulders, gently tapered waist, believable neck and clothing seams, lapels, cuffs, buttons, belts, cap and folds when appropriate. Avoid rigid rectangular chest, thick rubber arms, pale mitten hands, tube legs, random 3D spheres or cylinders. Fine dark ink limbs, small readable hands and shoes; consistent line thickness for shot scale.
- **Light and color:** restrained palette, directional illustrative shadow/highlight, subtle warm/cool response to scene. Preserve 2D style and dark ink leg/arm silhouettes; avoid volumetric shiny skin, harsh plastic lighting or paper-card look. Consistent hair, clothing, outlines and scale.
- **NPCs:** distinct roles, silhouette, hairstyle/clothes/age and purposeful actions (watch, react, serve, drive, work). No identical cloned heads in crowds. Match historical context and world-scale proportion of adults/children/vehicles/doors/furniture; make a common floor line and explicit comparison scale.

## 2. Character sheet gate — before animation

Create a clear actual image on neutral background, with character ID/name, role, palette, clothing and proportions. Include:
1. Face close-up and expressions: neutral, primary emotion, concern, surprise, smile/relief, blink/open mouth if needed.
2. Full-body front, meaningful three-quarter, true side profile and back on identical ground line. Opposite side or up/down if relevant. Same height, shoulders, haircut, accessories, neckline and palette. No fake side view derived by squashing front.
3. At least two story-specific action poses including hardest physical contact (grip, reach, sit, walk, crouch). Show near/far order, eye-line, wrist, joint connections, planted feet and prop scale.
4. Animals: anatomy-appropriate front, three-quarter, profile and back; consistent fur/markings, ears, muzzle, shoulder/hip/neck, four legs/paws, tail, collar/leash if used; include key actions and scale against a human or prop. No flat stack of circles.
5. Version ID (e.g. CIVILIAN-01/v02), reusable components and relevant color/scale measurements. Save sheet, rig, asset path, palette, approved name. User approves actual image; lock it. Reuse returning characters unchanged, new character gets new sheet. Change expression, pose, lighting and viewpoint, not identity. For continuity, lock body-part lengths, actual joint origins and near/far layering per rig, and keep age-specific variants deliberate.

Compare face silhouette, sleeve/shoulder, forearm, hand and full-body proportions directly against matched reference frame IDs. Long sleeves cover the upper arm and end in a clear cuff; fine dark hand/forearm remains attached to the correct wrist, not a loose pale mitten. Preserve fixed segment lengths and purposeful fingers. Repair faults yourself, repeat comparison, then show the actual image in chat with a simple Preview / What to check / Approve or changes. **If sheet looks like a generic circle-head diagram, reject and redraw before production.**

## 3. Real motion in a 3D world

Original direction-aware drawings or layered 2.5D rig maintain hand-drawn 2D identity, not a billboard spinning edge-on. Evaluate pose and layer order from camera orientation, time and real joint anchors; show true front/three-quarter/profile/rear, foreshortening and depth. Characters stay seated/grounded with scene shadows; scale/parallax/occlusion agree with 3D world.

- Shoulders → elbows → wrists → hands stay connected through sleeves. Bend at actual joints; no stretching or detached arms. Fingers/grip contact actual handles; propelled or held objects move with hand until release. Validate world and projected screen contacts. Check upper arms remain attached under sleeves; hands do not pass into tables; a release/hand-off uses a smooth constraint transition without wrist or elbow snaps.
- Hips → knees → ankles → feet retain lengths, plausible knee orientation and foot contact. Stance/swing, weight shift, planted-foot constraints, no skating, foot twist or clipping. Keep actual walking stride and knee plane consistent from wide and close shots. Sit on the actual seat; hands grip wheel and controls.
- Animal gait: four distinct near/far legs, shoulder/hip articulation, spine and weight shift, paws planted; neck silhouette, ears/head/tail motion, stable scale. Collar ring and hand are exact leash endpoints with natural slack/tension; no crossing props or floating rope. Supported body when carried, no clustered paws fused into one.
- Expression timing, anticipation, settle and readable reaction follow story; avoid motionless faces where emotion matters or gratuitous movement. Natural overlaps are fine only when the attachment and contact are clear.

## 4. Character QA gate

Compare actual approved sheet and matched-scale reference frames, then actual render crops and full frames. Review sequential motion strips at hard gait/turn/grip; one pretty still is not sufficient. Fail circle-head or wrong silhouette, disconnected hands/shoulders, stretched limbs, backwards knees, sliding feet, flat paper turns, unstable size, floating glasses, collar/rope mismatch, unnatural eyes and shadow mismatch. Record time/frame, character ID, symptom, cause and expected result. Patch only affected rig/action, prove with actual frames; avoid expensive broad rerenders.

Minimum 6–8-second playable proof including a turn, weight transfer and hardest story contact. Compare with approved sheet and reference categories, then review all cast across full-story preflight before native HD. Follow [SKILL.md](../../SKILL.md) and [production workflow](../../workflow/PRODUCTION.md), with user approvals and batched feedback.

