---
name: wh-camera
description: >-
  Directs unorthodox, cinema-grade camera angles, optical illusions (Vertigo/dolly-zoom,
  Dutch-tilt ceiling corner, frame-within-a-frame doorway, split-diopter, ground-level
  ant's-eye, crowd-POV chiaroscuro, tilted aerial diorama), 60 named master presets from
  ultra-dramatic (Tarantino, Oldboy, Sin City, Berserk, Kubrick, Raimi, Snorricam, Leone),
  ultra-atmospheric (Mignola, Fan Ho, Caravaggio, Friedrich, Vagabond, Wong Kar-wai,
  Beksiński, Crewdson, Noir Venetian slats, Double Exposure, Water-Surface Split, Infrared),
  and all-time greatest manga & cinema masterworks (Fujimoto, Sakamoto, Kubo, Ito, Ishida,
  Murata, Yukimura, Urasawa, Deakins, Lubezki, Tarkovsky, Bergman, Storaro, Bong Joon-ho,
  Nolan, Fincher, Ridley Scott), and anti-AI physical exposure/lighting for image-generation
  prompts (Google Flow, Imagen, Midjourney, Flux, etc.) regardless of art style. Use whenever
  writing or refining an image, comic panel, campaign recap, or thumbnail prompt so the result
  looks like intentional human cinematography/illustration rather than generic AI art, or
  whenever the user invokes wh-camera.
---

# `wh-camera` — Unorthodox Camera, 60 Master Presets & Anti-AI Exposure

This skill is **art-style agnostic**: it governs **camera placement, lens geometry, spatial blocking, optical illusions, and physical exposure/lighting**. Pair it with whatever rendering style the user wants (grimdark comic ink, oil painting, anime, 35mm photography, pixel art, etc.).

- **Standalone Repository (Visual Showcase & Source of Truth):** `~/dev/wh-camera` (`https://github.com/rem421/wh-camera`)
- **Live Installed Skill Path:** `~/.gemini/config/skills/wh-camera/`

## 1. Why Most AI Art Looks Like AI (9 Banned Clichés)

Never let an image prompt fall back to statistical defaults. Actively eliminate all 9:

1. **Eye-level flat camera** → Always place the lens unusually high, inches off the ground, wedged in a ceiling corner, inside a pit, behind a shoulder, through a frame/window, or tilted on a Dutch axis.
2. **Dead-center symmetrical portrait staring at the lens** → Push primary subjects off-center, show characters from behind/profile/cropped close to the edge, or stage candid mid-action poses where nobody poses for the camera.
3. **"Police lineup" group staging** → Never put 3–5 characters standing side-by-side at the same depth. Distribute them across **3–4 distinct depth planes** with independent, candid actions (one cropped tight in foreground, one midground, one entering a doorway, one slumped in shadow).
4. **Sourceless ambient "AI glow"** → Anchor every photon to a real physical light source (single candle, muzzle flash, narrow window slit, open doorway rain-light, burning barricade). Commit **35–80% of the frame to real dark shadow**.
5. **Uniform sharpness & flat depth** → Separate foreground, midground, and background with explicit **atmospheric perspective** (crisp dark foreground → layered haze/smoke → softer faded distance) and optical focal falloff.
6. **Floating diorama edges** → Ground paths/ledges must extend off the bottom edge right under the viewer's feet, and architectural/environmental frames (rafters, spears, smoke plumes, debris) should break past the 4 corners so the world feels infinite.
7. **Empty buzzwords** → Never write `"cinematic shot"`, `"epic view"`, `"masterpiece"`, `"8k"`, `"octane render"`, `"volumetric lighting everywhere"`. Describe concrete lens geometry, exact spatial coordinates, and physical light falloff instead.
8. **Dual-altitude scale collapse & "tiny mage on a pointy rock" cliché** → Never mash two incompatible camera altitudes into one frame (e.g., an orbital planetary horizon combined with a character perched on a foreground cliff ledge — it produces a fake Escher diorama). Commit to ONE physically true camera altitude, and avoid the generic `"tiny silhouetted figure on a crumbling pointy ledge"` fantasy trope unless deliberately invoking `FRIEDRICH-RUCKENFIGUR`.
9. **Fake vintage postcard borders & muddy washed-out blacks** → In Nano Banana / Imagen prompts, NEVER write `"weathered vintage paper grain"`, `"parchment"`, or `"muted watercolor wash"` — they trigger rounded antique cream frames around the edges and crush deep shadows into dull dusty beige. Always specify **full-bleed edge-to-edge framing (zero border, zero frame)** with **heavy pitch-black ink shadows and punchy high-contrast lighting**.

---

## 2. Five-Step Director's Workflow

Whenever drafting an image prompt, follow these 5 steps in order:

1. **Select a Preset (or Fuse 2)** from the **60 Master Presets** below (load [references/presets.md](./references/presets.md) for exact ready-to-drop English prompt modules, or [references/camera-arsenal.md](./references/camera-arsenal.md) for raw camera mechanics).
2. **Block 3+ Narrative Depth Planes (unless using an intentional minimalist/negative-space preset like `VAGABOND-SILENCE` or `MIGNOLA-VOID`):**
   - **Extreme Foreground (Frame Hook / Scale Anchor):** Close-to-lens element (cropped shoulder/weapon, iron bars, rain-streaked glass, open manhole, bare stone under viewer's feet).
   - **Midground (Primary Action / Tension):** The core dramatic beat, separated by clean negative space from competing elements.
   - **Background (Secondary Story / Vastness):** Either a contrasting secondary beat or vast atmospheric scale.
3. **Design Physical Exposure & Color/Value Logic** (load [references/lighting-and-exposure.md](./references/lighting-and-exposure.md)):
   - Pick **1–2 motivated physical light sources** and state explicitly what drops into deep shadow.
   - Use **Dual-Zone Color-Temperature Splits**, **Pure Monochrome Value-Contrast Voids**, **Caravaggio Tenebrism**, or **Selective-Color Chiaroscuro**.
4. **Run the 1-Second Readability & Anatomy Checks:**
   - **Breathing Gap:** Clean strip of mist/smoke/empty space between colliding silhouettes—no awkward overlap tangents.
   - **Silhouette Separation:** Subtle lighter mist, backlight, or rim light behind dark heads/shoulders so every key figure traces cleanly.
   - **Foreground Restraint:** Keep lower foreground darker and lower-contrast than the focal point.
   - **Strict Directional & Anatomical Locks:** When aiming weapons or crawling/lunging, lock **exact screen-left/screen-right eye alignment** (aiming eye behind scope OPEN, off-eye SHUT—never bulging) and **exact head-to-feet vector** so AI never flips crawl/aim direction.
5. **Apply Character Reference Hygiene (Google Flow / multi-reference tools):**
   - Put the cleanest character cutout (transparent PNG or white background) first.
   - Start with explicit `REFERENCE RULES:` mapping `image 1`, `image 2`, etc., explicitly stating what to strip (e.g., armor/weapons in prison scenes) or ignore if a reference has background clutter.

---

## 3. Quick Index of All 60 Master Presets (`references/presets.md`)

| # | Tier | Preset Name | Signature Look / Vibe | Best For |
| :-: | :--- | :--- | :--- | :--- |
| 01 | **Dramatic** | `TARANTINO-GRAVE` | 90° upward POV from inside dark pit/grave/trunk | Captive POV, ambush, opening vault/grave |
| 02 | **Dramatic** | `SNIPER-SCOPE-REFLECTION` | Oblique long-rifle barrel + smoked-glass scope reflection | Cold sniper shot, army devastation, precision |
| 03 | **Dramatic** | `OLDBOY-CUTAWAY` | Flat side-profile corridor cross-section | Exhausting chaotic hallway/prison brawl |
| 04 | **Dramatic** | `SIN-CITY-EXECUTION` | 22° Dutch-tilt monochrome + 1 vivid selective color | Brutal executions, revenge, bloody climax |
| 05 | **Dramatic** | `KUBRICK-BREAKDOWN` | Rigid symmetrical corridor + downward-head Kubrick stare | Madness, psychological snap, cold menace |
| 06 | **Dramatic** | `RAIMI-GROUND-RUSH` | 12mm fisheye skimming inches off mud | Charging monster, frantic chase, shock lunge |
| 07 | **Dramatic** | `UPSIDE-DOWN-DESCENT` | 180° completely inverted world | Warp/Chaos shift, hallucination, sanity break |
| 08 | **Scale** | `BLAME-MEGASTRUCTURE` | 2% human silhouette vs infinite cyclopean ruins | Ancient under-cities, Chaos fortresses, awe |
| 09 | **Scale** | `BERSERK-ECLIPSE` | Empty monochrome void + tiny kneeling ledge + white-hot god eyes | Kneeling before gods, pacts, viral thumbnails |
| 10 | **Scale** | `KUROSAWA-TELEPHOTO-WALL` | 200mm compressed rain + wall of spears/riders | Last stand, encirclement, looming horde |
| 11 | **Scale** | `AKIRA-SKY-CANYON` | 80° worm's-eye looking up narrow building canyon | Sky-beam, burning towers, crushing scale |
| 12 | **Scale** | `DIORAMA-CATACLYSM` | 60° tilted aerial isometric + smoke breaking top edge | Burning city, plague map, battle aftermath |
| 13 | **Thriller** | `VERTIGO-FRACTURE` | Ground-level split-diopter + Vertigo alley stretch | Party fracture, relentless threat vs resolve |
| 14 | **Thriller** | `DE-PALMA-SPLIT-BETRAYAL` | Vertical shadow split with razor-sharp near + far focus | Hidden dagger, poisoned cup, secret betrayal |
| 15 | **Thriller** | `THREE-ACT-DOORWAY` | Cropped foreground attacker + midground + oblivious doorway | Backstab while allies walk away, warm vs cold |
| 16 | **Thriller** | `DIRTY-VOYEUR-OVS` | 35% dark blurred foreground bars/door/shoulder | Eavesdropping, stalking, prison cell peek |
| 17 | **Thriller** | `KON-SHATTERED-MIRROR` | Distorted truth across broken mirror shards / puddle / blade | Corruption reveal, identity fracture, horror |
| 18 | **Moody** | `MIGNOLA-VOID` | 70% solid flat black shapes + 1 tiny candle/eye | Crypts, folklore dread, haunted vigils |
| 19 | **Moody** | `FAN-HO-GEOMETRIC-SLIT` | Razor-sharp diagonal light beam slicing foggy alley | Solitary arrival, poetic noir, quiet tension |
| 20 | **Moody** | `CARAVAGGIO-TENEBRISM` | 80% velvet blackness + 1 harsh high diagonal light beam | Secret oaths, tending wounds, grim portraits |
| 21 | **Moody** | `FRIEDRICH-RUCKENFIGUR` | Lone rear silhouette on precipice facing infinite sea of fog | Before battle, grief, cursed horizon, travel |
| 22 | **Moody** | `VAGABOND-SILENCE` | 85% wind-swept snow/ash/grass negative space | Calm before fatal slash, lonely aftermath |
| 23 | **Moody** | `WONG-KAR-WAI-RAIN-GLASS` | Exterior peering through rain-streaked glass into warm tavern | Exhausted party rest, melancholy rain night |
| 24 | **Moody** | `BEKSINSKI-BONE-MIST` | Decaying ossuary monoliths dissolving into dusty ash haze | Chaos wastes, dreamscapes, timeless dread |
| 25 | **Moody** | `CREWDSON-TWILIGHT-TABLEAU` | Wide cold blue-hour village + 1 warm glowing doorway | Eerie empty town, arrival at dusk, mystery |
| 26 | **Moody** | `SHADOW-ONLY-TELL` | Off-screen monster told purely via giant wall shadow | Vampire/demon approach, pure horror tease |
| 27 | **Dramatic** | `SNORRICAM-PANIC` | Chest-rigged face locked center while world spins in motion blur | Panic attack, berserk rush, curse onset |
| 28 | **Dramatic** | `LEONE-MEXICAN-STANDOFF` | 2.39:1 low holster/hand huge foreground vs distant rivals | Standoffs, quick-draw duels, western tension |
| 29 | **Dramatic** | `FISHEYE-PEEPHOLE` | Circular 180° door-peephole distortion bulging visitor | Terrifying knock at door, paranoia, ambush |
| 30 | **Dramatic** | `WHIP-PAN-IMPACT` | Violent horizontal motion streaks freezing sharp on strike | Blade clash, sudden off-screen ambush |
| 31 | **Scale** | `FORD-SEARCHERS-THRESHOLD` | 65% pitch-black interior framing 1 bright backlit doorway | Mythic departure, lone survivor, exile |
| 32 | **Scale** | `EGGERS-BOX-CLAUSTROPHOBIA` | Cramped 1.19:1 tall frame crushing low ceiling/pines onto center | Folk horror, cursed woods, archaic dread |
| 33 | **Scale** | `SHINKAI-VERTIGO-SKY` | 75% colossal storm/comet sky + tiny bottom-edge horizon figures | Cosmic omens, cataclysms, vast separation |
| 34 | **Thriller** | `NOIR-VENETIAN-SLATS` | Diagonal shutter/grate light stripes illuminating only 1 eye | Interrogations, scheming, hidden watchers |
| 35 | **Thriller** | `DOUBLE-EXPOSURE-GHOST` | Second haunting scene blooming inside dark character silhouette | Trauma, inner corruption, prophetic posters |
| 36 | **Thriller** | `WATER-SURFACE-SPLIT` | Half above misty water + half submerged revealing hidden horror | River ambush, drowned corpses, sea monsters |
| 37 | **Thriller** | `TILT-SHIFT-GOD-BOARD` | Narrow sharp focus band blurring top/bottom like chess pawns | Gods watching war, cruel fate, street ambush |
| 38 | **Moody** | `ANAMORPHIC-RAIN-BOKEH` | 2.39:1 backlit downpour, stretched oval bokeh & wet reflections | Brooding rain walk, noir aftermath |
| 39 | **Moody** | `INFRARED-BONE-WOODS` | 720nm Wood Effect: jet-black sky + ghostly bone-white trees | Fey/Chaos woods, spectral undead marches |
| 40 | **Moody** | `WES-PLANIMETRIC-DIORAMA` | Strict front-on symmetrical macabre storybook tableau | Cult councils, alchemist labs, eerie stillness |
| 41 | **Manga** | `FUJIMOTO-DEADPAN-ABYSS` | Static symmetrical lineup in infinite pitch-black void | Eldritch horror, uncanny dread, deadpan shock |
| 42 | **Manga** | `SAKAMOTO-CLIFF-VERTIGO` | Side-mount on sheer wall with 75% plunging drop-off | Extreme altitude vertigo, isolation, ascent |
| 43 | **Manga** | `SAMURA-BRUSH-CARNAGE` | Off-balance diagonal melee pivot + sweeping ink arcs | Desperate 1-vs-many swordfight, feral chaos |
| 44 | **Manga** | `KUBO-WHITE-VOID-DROP` | 80% pure-white empty void + sharp solid-black silhouette | Iconic reveal, power flex, editorial punch |
| 45 | **Manga** | `HAYASHIDA-SLUDGE-ALLEY` | 18mm maximalist industrial pipes, hooks, steam & grime | Underworld slums, dense gritty worldbuilding |
| 46 | **Manga** | `ITO-SPIRAL-HYPNOSIS` | Clouds, stone & crowd coiled into mathematical spiral | Creeping madness, cursed town, eldritch obsession |
| 47 | **Manga** | `ISHIDA-INK-FRACTURE` | Split close-up: calm realism vs raw jagged ink shatter | Mental snap, monster awakening, identity break |
| 48 | **Manga** | `MURATA-HORIZON-SPLIT` | Low 14mm radial shockwave tunnel tearing storm clouds open | God-tier strike, cataclysmic blast, kinetic scale |
| 49 | **Manga** | `YUKIMURA-SHIELD-WALL-CRUSH` | Mud-level upward look through locked splintered shields | Grinding medieval frontline, brutal war realism |
| 50 | **Manga** | `URASAWA-SHADOW-THRESHOLD` | Ordinary hallway doorframe slicing calm smiling face | Grounded thriller dread, polite psychopath |
| 51 | **Cinema** | `DEAKINS-FLARE-RUINS` | Midnight ruins lit solely by 1 falling incandescent flare | Night siege, sprinting silhouette, giant shadows |
| 52 | **Cinema** | `DEAKINS-SICARIO-DUSK` | 100mm telephoto ridge silhouettes descending into black | Covert raid, point of no return, twilight march |
| 53 | **Cinema** | `LUBEZKI-BREATH-ON-LENS` | 14mm 15cm close-up with breath fog & mud on lens glass | Raw survival melee, visceral deep-focus chaos |
| 54 | **Cinema** | `TARKOVSKY-FLOODED-ROOM` | Rain falling INSIDE ankle-deep flooded mirror sanctuary | Spiritual grief, dreamlike poetic melancholy |
| 55 | **Cinema** | `BERGMAN-PERSONA-DUALITY` | Stark monochrome frontal face + overlapping side profile | Split identity, twin dread, mental dominance |
| 56 | **Cinema** | `STORARO-APOCALYPSE-RIVER` | Eyes-only emerging above fire-lit black mirror river | Silent predator approach, river assassination |
| 57 | **Cinema** | `BONG-STAIRS-HIERARCHY` | Grand stairs trapping ragged shadow below luminous power | Class/power imbalance, dungeon-to-throne split |
| 58 | **Cinema** | `NOLAN-FOLDING-CITY` | Street curving 90° straight up into inverted sky wall | Warp/Chaos fold, dream collapse, arcane shock |
| 59 | **Cinema** | `FINCHER-FLASHLIGHT-CONE` | 85% pitch-black void sliced by 1 dusty lantern/light cone | Catacomb investigation, clue reveal, lurking horror |
| 60 | **Cinema** | `SCOTT-WHEAT-HAND-GRACE` | Waist-height shallow-DOF hand grazing backlit golden reeds | Bittersweet peace, mourning after war, afterlife |

---

## 4. Deep References (Load When Needed)

- **All 60 Named Master Presets (with exact copy-paste English modules):** [references/presets.md](./references/presets.md)
- **20 Raw Unorthodox Camera & Optical Mechanics:** [references/camera-arsenal.md](./references/camera-arsenal.md)
- **Anti-AI Exposure, Shadow Logic & KBashed Composition Stress-Tests:** [references/lighting-and-exposure.md](./references/lighting-and-exposure.md)

---

## 5. Mandatory Maintenance Rule — Adding New Presets or Camera Techniques

Whenever adding ANY new preset or major camera technique to `wh-camera`, **ALWAYS execute all 5 steps** so the skill and its visual GitHub showcase stay 100% synchronized:

1. **Register the Preset:** Add its full definition and copy-paste English `Camera & Exposure Module` to `references/presets.md` and add a row to the Quick Index table in `SKILL.md` (with the next sequential number `<NN>`).
2. **Generate a Dedicated 16:9 Showcase Image (unless the user explicitly asks to skip image generation for now):** Create `~/dev/wh-camera/assets/presets/<NN>-<preset-slug>.jpg` visually demonstrating the preset's exact camera geometry and exposure (prefer `image-generator` in the unified dark hand-inked showcase style; if image-generation quota is exhausted or deferred, mark `*(Showcase image pending)*` in `README.md` (or use verified cinema/art stills if requested — NEVER generate programmatic PIL/SVG diagrams)).
3. **Document in `~/dev/wh-camera/README.md`:** Add the new preset to the `README.md` quick index AND add its full showcase entry with the embedded preview image (or pending note), inspiration, mood/best-for summary, and copy-paste prompt module.
4. **Sync Live Skill & Dotfiles:** Copy updated `SKILL.md` and `references/` between `~/dev/wh-camera/` and `~/.gemini/config/skills/wh-camera/` (keep heavy `assets/` in `~/dev/wh-camera/` so `~/.gemini/config/skills/` and `~/dotfiles` stay lightweight), then run `~/dotfiles/sync.sh --only antigravity`.
5. **Commit & Push Both Repositories:** Commit and push changes to **`~/dev/wh-camera` (`rem421/wh-camera`)** and **`~/dotfiles` (`rem421/dotfiles`)** (after scanning for accidental secrets/tokens).
6. **Style-Anchor Discipline for Google Flow:** When generating scenes with clean white/transparent character cutouts (`Image 1`), keep prompts tight (~120–180 words) and optionally pair with a gritty dark environment style anchor (`Image 2`) so the generator doesn't flatten the scene into bright cel-shaded comic coloring.
