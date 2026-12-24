# 🎥 `wh-camera` — Unorthodox Cinematography, 60 Master Presets & Anti-AI Exposure

> **Art-style agnostic AI cinematography & visual direction skill** for **Antigravity**, **Google Flow (Imagen / Nano Banana)**, **Midjourney**, and **Flux**.
> Break out of flat, centered, sourceless "AI slop" by directing the virtual camera with real film, manga, graphic-novel, and fine-art composition presets.

---

## ✨ Why `wh-camera`?

Most AI images immediately look like AI because generators fall back to statistical averages: eye-level cameras, centered subjects staring blankly at the lens, flat "police lineup" character blocking, and sourceless ambient glow lighting every corner evenly.

`wh-camera` replaces generic buzzwords (`"cinematic"`, `"8k"`, `"epic"`, `"octane render"`) with **exact lens geometry, physical camera placement, multi-plane blocking, optical illusions, and motivated shadow/exposure rules** — completely independent of your target art style (comic ink, oil painting, anime, 35mm photography, dark fantasy, sci-fi, etc.).

### Quick Install (Antigravity Global Skill)

```bash
git clone https://github.com/rem421/wh-camera.git ~/dev/wh-camera
~/dev/wh-camera/scripts/install-skill.sh
```

Then invoke `/wh-camera` in Antigravity, or call any preset directly by name:
> *`/wh-camera` generate a scene of a rogue hiding in a rainy tavern using `WONG-KAR-WAI-RAIN-GLASS`*
> *`/wh-camera` combine `MIGNOLA-VOID` + `TARANTINO-GRAVE` for an ambush in a crypt*

---

## 📑 Quick Navigation — All 60 Master Presets

| Tier | Presets |
| :--- | :--- |
| **🔥 Tier 1 — Ultra-Dramatic & Visceral** | [01 `TARANTINO-GRAVE`](#01-tarantino-grave) · [02 `SNIPER-SCOPE-REFLECTION`](#02-sniper-scope-reflection) · [03 `OLDBOY-CUTAWAY`](#03-oldboy-cutaway) · [04 `SIN-CITY-EXECUTION`](#04-sin-city-execution) · [05 `KUBRICK-BREAKDOWN`](#05-kubrick-breakdown) · [06 `RAIMI-GROUND-RUSH`](#06-raimi-ground-rush) · [07 `UPSIDE-DOWN-DESCENT`](#07-upside-down-descent) · [27 `SNORRICAM-PANIC`](#27-snorricam-panic) · [28 `LEONE-MEXICAN-STANDOFF`](#28-leone-mexican-standoff) · [29 `FISHEYE-PEEPHOLE`](#29-fisheye-peephole) · [30 `WHIP-PAN-IMPACT`](#30-whip-pan-impact) |
| **🏔️ Tier 2 — Monumental Scale & Cosmic Dread** | [08 `BLAME-MEGASTRUCTURE`](#08-blame-megastructure) · [09 `BERSERK-ECLIPSE`](#09-berserk-eclipse) · [10 `KUROSAWA-TELEPHOTO-WALL`](#10-kurosawa-telephoto-wall) · [11 `AKIRA-SKY-CANYON`](#11-akira-sky-canyon) · [12 `DIORAMA-CATACLYSM`](#12-diorama-cataclysm) · [31 `FORD-SEARCHERS-THRESHOLD`](#31-ford-searchers-threshold) · [32 `EGGERS-BOX-CLAUSTROPHOBIA`](#32-eggers-box-claustrophobia) · [33 `SHINKAI-VERTIGO-SKY`](#33-shinkai-vertigo-sky) |
| **🔪 Tier 3 — Psychological Tension & Betrayal** | [13 `VERTIGO-FRACTURE`](#13-vertigo-fracture) · [14 `DE-PALMA-SPLIT-BETRAYAL`](#14-de-palma-split-betrayal) · [15 `THREE-ACT-DOORWAY`](#15-three-act-doorway) · [16 `DIRTY-VOYEUR-OVS`](#16-dirty-voyeur-ovs) · [17 `KON-SHATTERED-MIRROR`](#17-kon-shattered-mirror) · [34 `NOIR-VENETIAN-SLATS`](#34-noir-venetian-slats) · [35 `DOUBLE-EXPOSURE-GHOST`](#35-double-exposure-ghost) · [36 `WATER-SURFACE-SPLIT`](#36-water-surface-split) · [37 `TILT-SHIFT-GOD-BOARD`](#37-tilt-shift-god-board) |
| **🌫️ Tier 4 — Ultra-Atmospheric, Moody & Poetic** | [18 `MIGNOLA-VOID`](#18-mignola-void) · [19 `FAN-HO-GEOMETRIC-SLIT`](#19-fan-ho-geometric-slit) · [20 `CARAVAGGIO-TENEBRISM`](#20-caravaggio-tenebrism) · [21 `FRIEDRICH-RUCKENFIGUR`](#21-friedrich-ruckenfigur) · [22 `VAGABOND-SILENCE`](#22-vagabond-silence) · [23 `WONG-KAR-WAI-RAIN-GLASS`](#23-wong-kar-wai-rain-glass) · [24 `BEKSINSKI-BONE-MIST`](#24-beksinski-bone-mist) · [25 `CREWDSON-TWILIGHT-TABLEAU`](#25-crewdson-twilight-tableau) · [26 `SHADOW-ONLY-TELL`](#26-shadow-only-tell) · [38 `ANAMORPHIC-RAIN-BOKEH`](#38-anamorphic-rain-bokeh) · [39 `INFRARED-BONE-WOODS`](#39-infrared-bone-woods) · [40 `WES-PLANIMETRIC-DIORAMA`](#40-wes-planimetric-diorama) |
| **🖋️ Tier 6 — All-Time Greatest Manga Masterworks** | [41 `FUJIMOTO-DEADPAN-ABYSS`](#41-fujimoto-deadpan-abyss) · [42 `SAKAMOTO-CLIFF-VERTIGO`](#42-sakamoto-cliff-vertigo) · [43 `SAMURA-BRUSH-CARNAGE`](#43-samura-brush-carnage) · [44 `KUBO-WHITE-VOID-DROP`](#44-kubo-white-void-drop) · [45 `HAYASHIDA-SLUDGE-ALLEY`](#45-hayashida-sludge-alley) · [46 `ITO-SPIRAL-HYPNOSIS`](#46-ito-spiral-hypnosis) · [47 `ISHIDA-INK-FRACTURE`](#47-ishida-ink-fracture) · [48 `MURATA-HORIZON-SPLIT`](#48-murata-horizon-split) · [49 `YUKIMURA-SHIELD-WALL-CRUSH`](#49-yukimura-shield-wall-crush) · [50 `URASAWA-SHADOW-THRESHOLD`](#50-urasawa-shadow-threshold) |
| **🎬 Tier 7 — All-Time Greatest Cinema Masterworks** | [51 `DEAKINS-FLARE-RUINS`](#51-deakins-flare-ruins) · [52 `DEAKINS-SICARIO-DUSK`](#52-deakins-sicario-dusk) · [53 `LUBEZKI-BREATH-ON-LENS`](#53-lubezki-breath-on-lens) · [54 `TARKOVSKY-FLOODED-ROOM`](#54-tarkovsky-flooded-room) · [55 `BERGMAN-PERSONA-DUALITY`](#55-bergman-persona-duality) · [56 `STORARO-APOCALYPSE-RIVER`](#56-storaro-apocalypse-river) · [57 `BONG-STAIRS-HIERARCHY`](#57-bong-stairs-hierarchy) · [58 `NOLAN-FOLDING-CITY`](#58-nolan-folding-city) · [59 `FINCHER-FLASHLIGHT-CONE`](#59-fincher-flashlight-cone) · [60 `SCOTT-WHEAT-HAND-GRACE`](#60-scott-wheat-hand-grace) |

> **Note on Showcase Visuals:** All **60/60** presets include visual previews — `01–19` and `22` (**20/60**) feature custom unified dark-fantasy ink-and-wash AI showcase renders, while `20, 21, 23–60` (**40/60**) feature verified cinema, manga, photography, and fine-art reference stills (with ready-to-render Nano Banana upgrade prompts available).

---

## 🔥 Tier 1 — Ultra-Dramatic & Visceral Impact

### 01. `TARANTINO-GRAVE`
**Inside-the-Pit / Coffin / Trapdoor Shot** · *Inspiration: Quentin Tarantino (`Reservoir Dogs`, `Pulp Fiction`)*
**Best for:** Captive POV, sudden ambush, executions, opening a secret vault or grave.

![TARANTINO-GRAVE](./assets/presets/01-tarantino-grave.jpg)

```text
Extreme 90-degree upward pit-POV shot (16mm wide lens) positioned flat on the dark bottom inside an open [grave / cellar trapdoor / iron chest / dungeon pit], staring straight up out of pitch blackness framed by the jagged dark rim around all four edges; silhouetted characters lean menacingly over the opening against a stark backlit sky/torchlight, looking straight down at the viewer with heavy underside shadows.
```

---

### 02. `SNIPER-SCOPE-REFLECTION`
**Oblique Rifle-Barrel + Curved Scope-Lens Reflection** · *Inspiration: Classic Sniper Cinema & Grimdark Graphic Novels*
**Best for:** Cold-blooded precision, distant devastation triggered by a single shot, sniper ambushes.

![SNIPER-SCOPE-REFLECTION](./assets/presets/02-sniper-scope-reflection.jpg)

```text
Oblique weapon-barrel close-up (24mm–50mm forced perspective, subtle 8-degree Dutch tilt) looking tightly back along a long, smoking dark-iron-and-wood rifle/musket barrel mounted with a weathered brass telescopic sniper scope straight into the marksman's cheek-welded aiming face; anatomically strict sniper alignment (aiming eye behind the scope OPEN and sharply narrowed, off-eye SQUINTED SHUT—never bulging); the curved, dark smoked-glass front lens of the scope crisply reflects the apocalyptic distant target/explosion framed by a thin black crosshair (+), lit solely by off-screen firelight from in front.
```

---

### 03. `OLDBOY-CUTAWAY`
**Side-Profile Architectural Cross-Section Brawl** · *Inspiration: Park Chan-wook (`Oldboy`)*
**Best for:** Exhausting, brutal, chaotic hallway melees, prison riots, cramped corridor fights.

![OLDBOY-CUTAWAY](./assets/presets/03-oldboy-cutaway.jpg)

```text
Unorthodox flat lateral side-profile cross-section perspective (50mm lens, perpendicular to a long narrow corridor wall sliced open like an architectural cutaway): the entire chaotic, desperate brawl unfolds across a single tight horizontal plane from left to right inside a cramped, dingy hallway, with battered fighters staggering, swinging, and collapsing against stained walls under harsh flickering overhead light and drifting dust.
```

---

### 04. `SIN-CITY-EXECUTION`
**22° Dutch-Tilt Selective-Color Chiaroscuro** · *Inspiration: Frank Miller (`Sin City`), Kentaro Miura (`Berserk`)*
**Best for:** Brutal executions, revenge beats, bloody turning points, high-impact splash panels.

![SIN-CITY-EXECUTION](./assets/presets/04-sin-city-execution.jpg)

```text
Extreme low-angle 18mm wide shot canted at a violent 22-degree Dutch tilt with radical forced perspective: stark, brutal high-contrast monochrome black-and-white/charcoal ink chiaroscuro where 60% of the frame drops into solid pitch-black shadows and ONE single hyper-saturated selective color (vivid blood-crimson / toxic emerald / blazing gold) explodes across the [blade / splatter / giant moon / magic], maximizing visceral graphic-novel shock.
```

---

### 05. `KUBRICK-BREAKDOWN`
**Symmetrical Corridor + Kubrick Stare** · *Inspiration: Stanley Kubrick (`The Shining`, `A Clockwork Orange`)*
**Best for:** Sanity snapping, cold unhinged menace, psychological horror, inescapable entrapment.

![KUBRICK-BREAKDOWN](./assets/presets/05-kubrick-breakdown.jpg)

```text
Oppressively rigid one-point symmetrical corridor perspective (28mm lens) locking the vanishing point dead-center behind an off-kilter psychological focal subject; the subject tilts their head sharply downward while glaring straight upward from beneath heavy furrowed brows directly into the lens (the Kubrick stare), flanked by claustrophobic converging walls and cold clinical shadows.
```

---

### 06. `RAIMI-GROUND-RUSH`
**12mm Fisheye Ankle-Level Predator Lunge** · *Inspiration: Sam Raimi (`Evil Dead`)*
**Best for:** Charging beasts, frantic chases, sudden supernatural lunges, raw kinetic shock.

![RAIMI-GROUND-RUSH](./assets/presets/06-raimi-ground-rush.jpg)

```text
Hyper-kinetic 12mm ultra-wide fisheye shot skimming inches above the mud/floorboards with pronounced barrel distortion violently curving trees, walls, and doorways inward toward the edges; the lunging [monster/character/weapon] thrusts hugely oversized into the foreground corner while trailing limbs and chasing threats whip backward along warped perspective lines.
```

---

### 07. `UPSIDE-DOWN-DESCENT`
**180° Inverted Reality Roll** · *Inspiration: Gaspar Noé & Surreal Psychological Horror*
**Best for:** Entering another dimension, Warp/Chaos shifts, hallucinations, sanity fracturing.

![UPSIDE-DOWN-DESCENT](./assets/presets/07-upside-down-descent.jpg)

```text
Disorienting 180-degree completely upside-down inverted camera composition: the entire physical world is flipped vertically so stone floors and characters' feet anchor along the TOP edge of the frame while towering arches, ceilings, and hanging chains drop into the abyss at the BOTTOM edge, creating immediate visceral vertigo and fractured reality.
```

---

## 🏔️ Tier 2 — Monumental Scale & Cosmic Dread

### 08. `BLAME-MEGASTRUCTURE`
**2%-Human Abyssal Architecture** · *Inspiration: Tsutomu Nihei (`Blame!`), Denis Villeneuve (`Dune`)*
**Best for:** Ancient under-cities, Chaos fortresses, impossibly vast ruins, cosmic insignificance.

![BLAME-MEGASTRUCTURE](./assets/presets/08-blame-megastructure.jpg)

```text
Colossal megastructure wide-angle perspective (21mm lens) where tiny human figures occupy less than 2% of the frame on a razor-thin stone bridge/walkway in the lower third, utterly dwarfed by impossibly vast, cyclopean monolithic architecture, endless descending shafts, and titanic brutalist pillars vanishing into layered atmospheric mist in every direction with zero visible horizon or ceiling.
```

---

### 09. `BERSERK-ECLIPSE`
**Monochrome Void + Tiny Kneeling Scale** · *Inspiration: Kentaro Miura (`Berserk`) + KBashed Thumbnail Scale*
**Best for:** Kneeling before gods, eldritch pacts, cosmic terror, viral YouTube thumbnails.

![BERSERK-ECLIPSE](./assets/presets/09-berserk-eclipse.jpg)

```text
Immersive low three-quarter behind-the-shoulder perspective inside an endless, empty monochromatic void of pure nothingness: a tiny kneeling figure on a bare pitch-black ledge extending off the bottom edge right under the viewer's feet faces across a wide clean gap of swirling colored haze toward an incomprehensible, god-scaled dark silhouette looming across the upper-right; strict 3-value monochrome exposure (pitch-black foreground -> deep saturated [crimson/emerald/amber] void -> blinding incandescent white-hot eyes locked straight down).
```

---

### 10. `KUROSAWA-TELEPHOTO-WALL`
**200mm Compressed Rain-and-Spear Wall** · *Inspiration: Akira Kurosawa (`Seven Samurai`, `Ran`)*
**Best for:** Facing an army alone, last stands, looming cavalry hordes, inescapable encirclement.

![KUROSAWA-TELEPHOTO-WALL](./assets/presets/10-kurosawa-telephoto-wall.jpg)

```text
Extreme 200mm telephoto lens compression slicing through torrential diagonal rain and thick drifting battlefield smoke: distance flattens dramatically so hundreds of dark armored warriors, raised spears, and tattered war banners stack densely like a suffocating vertical wall directly behind one solitary, stoic off-center foreground figure.
```

---

### 11. `AKIRA-SKY-CANYON`
**80° Worm's-Eye Architectural Crush** · *Inspiration: Katsuhiro Otomo (`Akira`)*
**Best for:** City collapses, arcane sky-beams, towering cathedrals, feeling crushed by the world.

![AKIRA-SKY-CANYON](./assets/presets/11-akira-sky-canyon.jpg)

```text
Extreme 80-degree worm's-eye upward perspective (14mm wide lens) lying flat on the wet street looking almost vertically up past foreground silhouettes so towering, tilting medieval buildings/gothic spires converge sharply toward the top center, crushing the sky into a narrow jagged canyon split by a blinding column of [fire / lightning / moonlit smoke].
```

---

### 12. `DIORAMA-CATACLYSM`
**60° Tilted Aerial Isometric War-Map** · *Inspiration: Grimdark Cartography & Epic Siege Panoramas*
**Best for:** Burning cities, spreading plagues, siege overviews, grand chapter aftermaths.

![DIORAMA-CATACLYSM](./assets/presets/12-diorama-cataclysm.jpg)

```text
High-altitude 60-degree tilted aerial isometric bird's-eye perspective hovering over an entire [city / river crossing / battlefield] like a living grimdark diorama; a colossal dark column of smoke rises vertically and breaks straight past the top border of the frame, while two competing narrative light zones (e.g., blazing orange inferno vs. creeping eerie green mist or cold moonlight) divide the landscape.
```

---

## 🔪 Tier 3 — Psychological Tension, Paranoia & Betrayal

### 13. `VERTIGO-FRACTURE`
**Ground-Level Split-Diopter + Vertigo Stretch** · *Inspiration: Alfred Hitchcock (`Vertigo`) + Split-Diopter*
**Best for:** Party fractures, unstoppable threats crawling closer, emotional chasms under gunfire.

![VERTIGO-FRACTURE](./assets/presets/13-vertigo-fracture.jpg)

```text
Extreme ground-level 16mm wide-angle shot canted at a 12-degree Dutch tilt combining Split-Diopter dual focus with Vertigo perspective stretch: an aggressive, terrifying foreground subject looms razor-sharp inches from the lens in one bottom corner while the opposing figure(s) stand equally razor-sharp across a violently stretched corridor/rift that pulls the walls steeply backward to amplify dread and emotional separation.
```

---

### 14. `DE-PALMA-SPLIT-BETRAYAL`
**Hard Vertical Shadow Split-Diopter** · *Inspiration: Brian De Palma (`Blow Out`, `The Untouchables`)*
**Best for:** Secret daggers drawn behind the back, poisoned cups, hidden assassins while targets smile unaware.

![DE-PALMA-SPLIT-BETRAYAL](./assets/presets/14-de-palma-split-betrayal.jpg)

```text
Classic Brian De Palma split-diopter composition divided cleanly down the middle by a dark vertical pillar or doorway shadow: on the extreme foreground side inches from the lens, a tight razor-sharp close-up reveals [a gloved hand gripping a hidden blade / poisoned vial / cold watching eye], while on the opposite side deep in the background, [the unwitting target/scene] plays out simultaneously in equally sharp, crisp focus.
```

---

### 15. `THREE-ACT-DOORWAY`
**Extreme Foreground Cut-In + Frame-Within-a-Frame** · *Inspiration: Classic Noir & 3-Plane Comic Staging*
**Best for:** Backstabbing while oblivious allies walk away outside, warm-interior vs. cold-exterior contrast.

![THREE-ACT-DOORWAY](./assets/presets/15-three-act-doorway.jpg)

```text
Three-plane frame-within-a-frame narrative shot: filling one entire foreground edge in tight cropped close-up, [Subject A] acts decisively into the center midground toward [Subject B]; directly behind them, an open rectangular doorway frames a contrasting cold exterior world where [Subject C / oblivious allies] recede down a rain-slicked street—enforcing a sharp warm-interior vs. cold-exterior color-temperature split.
```

---

### 16. `DIRTY-VOYEUR-OVS`
**Heavy Foreground Obstruction Spy-Shot** · *Inspiration: Neo-Noir & Documentary Claustrophobia*
**Best for:** Eavesdropping, stalking, prison-cell peeks, illicit deals, paranoia.

![DIRTY-VOYEUR-OVS](./assets/presets/16-dirty-voyeur-ovs.jpg)

```text
Claustrophobic "dirty" voyeuristic shot where 35% of the foreground edges are heavily obstructed by dark, close-to-lens [iron cell bars / cracked wooden slats / a blurred dark shoulder / half-closed heavy door], forcing the viewer to peer guiltily through the narrow gap at the dimly illuminated covert scene unfolding unaware beyond.
```

---

### 17. `KON-SHATTERED-MIRROR`
**Fractured Reflection Reveal** · *Inspiration: Satoshi Kon (`Perfect Blue`, `Paprika`)*
**Best for:** Identity crises, Chaos corruption reveals, seeing the monster behind you, broken minds.

![KON-SHATTERED-MIRROR](./assets/presets/17-kon-shattered-mirror.jpg)

```text
Surreal macro reflection composition dominated by [jagged shattered mirror shards / a dark rain puddle / the gleaming flat of a battle-scarred blade] in the foreground, fracturing and distorting the reflected face or looming monstrous true form across separate angled shards while the dim real environment falls softly out of focus around the edges.
```

---

## 🌫️ Tier 4 — Ultra-Atmospheric, Moody & Poetic

### 18. `MIGNOLA-VOID`
**70% Autonomous Solid Black + Tiny Glowing Anchor** · *Inspiration: Mike Mignola (`Hellboy`, `B.P.R.D.`)*
**Best for:** Ancient crypts, haunted swamps, campfire vigils, stark folklore dread.

![MIGNOLA-VOID](./assets/presets/18-mignola-void.jpg)

```text
Graphic Mike Mignola chiaroscuro composition treating massive, flat, autonomous blocks of solid pitch-black ink as primary architectural shapes devouring 70% of the frame; hard blocky silhouettes of crumbling stonework and hunched figures emerge only where ONE minuscule lone practical light source (a tiny flickering candle, lantern, or glowing eye) cuts a crisp pocket of warm light out of the overwhelming black void.
```

---

### 19. `FAN-HO-GEOMETRIC-SLIT`
**Razor-Sharp Diagonal Light Beam & Shadow** · *Inspiration: Fan Ho (`Approaching Shadow`)*
**Best for:** Quiet solitary walks, ominous arrivals, eerie medieval alleys, timeless noir poetry.

![FAN-HO-GEOMETRIC-SLIT](./assets/presets/19-fan-ho-geometric-slit.jpg)

```text
Minimalist Fan Ho geometric chiaroscuro composition (50mm lens): a vast, textured medieval alley, stairway, or ruined hall is sliced cleanly in two by a single razor-sharp diagonal triangle of [cold moonlight / dusty afternoon sun / lantern shaft] cutting through heavy ambient mist; one solitary silhouetted figure stands right at the threshold where blazing light meets absolute geometric shadow, casting a long stark shadow across the wall.
```

---

### 20. `CARAVAGGIO-TENEBRISM`
**80% Velvet Darkness + Single High Diagonal Beam** · *Inspiration: Caravaggio (Baroque Tenebrism)*
**Best for:** Secret councils, tending fatal wounds, grim oaths, confessions, sculptural portraits.

![CARAVAGGIO-TENEBRISM](./assets/presets/20-caravaggio-tenebrism.jpg)

```text
Baroque Caravaggio Tenebrism exposure: 80% of the frame dissolves into deep, impenetrable velvet blackness with zero background clutter; a single harsh, narrow diagonal shaft of light from a high unseen cellar window/grate rakes fiercely across weathered faces, scarred hands, and gleaming metal edges, carving dramatic sculptural relief directly out of total darkness.
```

---

### 21. `FRIEDRICH-RUCKENFIGUR`
**Lone Rear Silhouette Contemplating Infinite Fog** · *Inspiration: Caspar David Friedrich (`Wanderer above the Sea of Fog`)*
**Best for:** Calm before battle, quiet grief, overlooking cursed lands, melancholic journeys.

![FRIEDRICH-RUCKENFIGUR](./assets/presets/21-friedrich-ruckenfigur.jpg)

```text
Haunting Romantic Rückenfigur composition (35mm wide lens): a solitary hooded or cloaked figure stands seen completely from behind on a dark, windswept jagged precipice/parapet in the lower foreground, gazing silently out across an infinite, swallowing ocean of layered cold mountain fog, dead black pines, or distant ruined spires fading progressively lighter into atmospheric mist.
```

---

### 22. `VAGABOND-SILENCE`
**85% Wind-Swept Negative Space Before the Slash** · *Inspiration: Takehiko Inoue (`Vagabond`)*
**Best for:** Standoffs before fatal duels, desolate winter roads, quiet exhaustion after carnage.

![VAGABOND-SILENCE](./assets/presets/22-vagabond-silence.jpg)

```text
Extreme minimalist negative-space composition (85% empty atmospheric expanse): tiny off-center figures anchored near the bottom edge are surrounded by a vast, quiet, overwhelming expanse of [falling snow / wind-swept tall dead grass / drifting ash / heavy rain fog], using sheer emptiness and stillness to build unbearable quiet tension.
```

---

### 23. `WONG-KAR-WAI-RAIN-GLASS`
**Through Rain-Streaked Window into Warm Interior** · *Inspiration: Wong Kar-wai (`In the Mood for Love`)*
**Best for:** Lonely tavern nights, exhausted parties resting, wistful melancholy, noir city rain.

![WONG-KAR-WAI-RAIN-GLASS](./assets/presets/23-wong-kar-wai-rain-glass.jpg)

```text
Intimate exterior-looking-in voyeuristic framing shot directly THROUGH a cold, rain-streaked, condensation-fogged medieval tavern or carriage window pane: dark water droplets and wooden mullions catch cold blue night reflections in the extreme foreground, while inside through the blurred glass, warm golden candlelight softly illuminates weary, candid silhouettes lost in quiet exhaustion.
```

---

### 24. `BEKSINSKI-BONE-MIST`
**Surreal Ossuary Haze & Timeless Melancholy** · *Inspiration: Zdzisław Beksiński*
**Best for:** Cursed wastelands, Chaos wastes, plague ruins, oppressive nightmare dreamscapes.

![BEKSINSKI-BONE-MIST](./assets/presets/24-beksinski-bone-mist.jpg)

```text
Oppressive Zdzisław Beksiński surreal atmospheric perspective (28mm wide lens): vast, decaying skeletal cathedral arches and organic weathered monoliths dissolve softly into thick, dusty ochre-ash and bone-grey mist with subtle sourceless twilight pallor; a minuscule lone wanderer in the lower third trudges slowly across cracked ash, utterly swallowed by ancient silent dread.
```

---

### 25. `CREWDSON-TWILIGHT-TABLEAU`
**Uncanny Blue-Hour Village Stillness** · *Inspiration: Gregory Crewdson (`Twilight`)*
**Best for:** Eerie empty villages, creepy arrivals at dusk, frozen aftermaths, mystery hooks.

![CREWDSON-TWILIGHT-TABLEAU](./assets/presets/25-crewdson-twilight-tableau.jpg)

```text
Uncanny, theatrical wide-angle blue-hour twilight tableau (35mm lens): a deserted, rain-slicked cobblestone village street steeped in deep cold indigo dusk and low curling ground fog; far off-center, a single warm glowing open doorway or solitary swinging street lantern spills a stark pool of amber light across wet mud onto one lone motionless figure or ominous clue, freezing the frame in eerie cinematic suspense.
```

---

### 26. `SHADOW-ONLY-TELL`
**Expressionist Giant Cast-Shadow Threat** · *Inspiration: F.W. Murnau (`Nosferatu`, German Expressionism)*
**Best for:** Unseen monsters approaching, vampire/demon dread, hiding in fear, horror teases.

![SHADOW-ONLY-TELL](./assets/presets/26-shadow-only-tell.jpg)

```text
German Expressionist cast-shadow horror composition: the approaching monster or killer remains completely OFF-SCREEN; only its terrifying, monstrously elongated, distorted pitch-black shadow stretches violently up a damp textured stone wall and stairwell across the frame, swallowing a small, tense foreground character illuminated by a single low flickering candle.
```

---

## ⚡ Expansion Pack — Presets 27–40 (Kinetic, Experimental & Cinema Classics)

### 27. `SNORRICAM-PANIC`
**Body-Rigged Panic & Spinning World** · *Inspiration: Darren Aronofsky (`Requiem for a Dream`, `Pi`)*
**Best for:** Sudden panic attacks, berserk frenzy, poison/curse onset, fleeing through chaos.

![SNORRICAM-PANIC](./assets/presets/27-snorricam-panic.jpg)

```text
Body-rigged Snorricam chest-mount perspective (20mm wide lens): the character's frantic, sweat-and-blood-streaked face and upper shoulders stay locked rigidly sharp dead-center in the foreground while the entire surrounding corridor, crowd, and architecture tilt and whip violently backward in dizzying radial motion blur and chaotic diagonal streaks, lit by harsh strobing practical torchlight.
```

---

### 28. `LEONE-MEXICAN-STANDOFF`
**Ultra-Wide Holster/Weapon Foreground Cut-In** · *Inspiration: Sergio Leone (`The Good, the Bad and the Ugly`)*
**Best for:** Mexican standoffs, quick-draw duels, tense confrontations before the first shot.

![LEONE-MEXICAN-STANDOFF](./assets/presets/28-leone-mexican-standoff.jpg)

```text
Ultra-wide 2.39:1 Sergio Leone low hip-height standoff composition (deep focus): filling the extreme lower-left foreground huge and razor-sharp, one duelist's weathered gloved hand hovers tensely inches above a holstered flintlock pistol/sword pommel while across a vast wind-swept dusty plaza in crisp deep focus, two rival figures stand small, motionless, and ready beneath harsh raking late-afternoon shadows.
```

---

### 29. `FISHEYE-PEEPHOLE`
**180° Circular Door-Peephole Distortion** · *Inspiration: Thriller Surveillance & 180° Peephole Optics*
**Best for:** Terrifying visitors knocking at the door, paranoia, monsters at the threshold.

![FISHEYE-PEEPHOLE](./assets/presets/29-fisheye-peephole.jpg)

```text
Circular 180-degree extreme fisheye door-peephole perspective framed inside a crushed pitch-black circular vignette: a menacing visitor's face and raised weapon bulge grotesquely large inches from the distorted curved glass at the center while the dim hallway walls and doorway behind them warp steeply into a claustrophobic spherical bubble under a single harsh overhead hallway lamp.
```

---

### 30. `WHIP-PAN-IMPACT`
**Kinetic Horizontal Motion-Blur Slash** · *Inspiration: Edgar Wright, Shinichirō Watanabe (`Cowboy Bebop`)*
**Best for:** Lightning-fast blade clashes, sudden off-screen ambushes, explosive kinetic turns.

![WHIP-PAN-IMPACT](./assets/presets/30-whip-pan-impact.jpg)

```text
Dynamic whip-pan kinetic action frame: violent horizontal speed-blur streaks tear across the background architecture and outer edges as if the camera whipped sideways at breakneck speed, snapping to a razor-sharp frozen focal point right on the explosive collision of [clashing steel blades / sudden lunging strike / impact sparks] in off-center composition.
```

---

### 31. `FORD-SEARCHERS-THRESHOLD`
**Pitch-Black Interior Framing Bright Doorway** · *Inspiration: John Ford (`The Searchers`)*
**Best for:** Mythic departures, lone survivors stepping into fire/wasteland, solemn exile.

![FORD-SEARCHERS-THRESHOLD](./assets/presets/31-ford-searchers-threshold.jpg)

```text
Iconic John Ford threshold framing: 65% of the frame is swallowed by the unlit, pitch-black dark interior of a ruined cabin, crypt, or tavern acting as a stark black architectural border around a single tall rectangular open doorway dead-center; standing squarely in the bright backlit threshold, one dark solid silhouette gazes out into a blazing sun-bleached wasteland or burning horizon.
```

---

### 32. `EGGERS-BOX-CLAUSTROPHOBIA`
**Cramped Vertical 1.19:1 Folk-Horror Compression** · *Inspiration: Robert Eggers (`The Lighthouse`, `The Witch`)*
**Best for:** Folk horror, suffocating paranoia, cursed forests, archaic dread.

![EGGERS-BOX-CLAUSTROPHOBIA](./assets/presets/32-eggers-box-claustrophobia.jpg)

```text
Oppressive, boxy vertical-weighted folk-horror composition (cramped 1.19:1 / 4:3 antique frame feel with dark pillarbox tension): dead-center rigid portraiture trapped beneath crushing low beamed ceilings or towering dead black pines closing in vertically, lit strictly by one sputtering oil lantern or overcast slate-grey sky with raw, archaic historical-photograph stillness.
```

---

### 33. `SHINKAI-VERTIGO-SKY`
**75% Colossal Towering Sky & Tiny Horizon Figures** · *Inspiration: Makoto Shinkai (`Your Name`)*
**Best for:** Epic omens in the sky, blood-comets, approaching cataclysms, vast separation.

![SHINKAI-VERTIGO-SKY](./assets/presets/33-shinkai-vertigo-sky.jpg)

```text
Sweeping vertical-weighted wide panorama where 75% of the frame is dominated by an impossibly towering, hyper-detailed sky filled with colossal backlit storm anvils, a blazing red comet, or a fractured celestial eclipse; tiny silhouetted figures stand anchored along the extreme bottom 15% horizon connected by stark receding leading lines (a ruined stone bridge, cliff road, or long staircase).
```

---

### 34. `NOIR-VENETIAN-SLATS`
**Striped Shutter / Grate Shadow Slicing Face** · *Inspiration: Classic Film Noir (`Double Indemnity`, `The Third Man`)*
**Best for:** Interrogations, noir intrigue, hidden watchers, scheming, moral corruption.

![NOIR-VENETIAN-SLATS](./assets/presets/34-noir-venetian-slats.jpg)

```text
Classic high-contrast Film Noir Venetian-blinds lighting (50mm lens): razor-sharp alternating diagonal stripes of hard cold moonlight and pitch-black shadow cast through wooden window slats or iron cathedral grates slice rhythmically across a darkened room and right across the character's weathered face—aligning one bright sliver of light strictly across their cold, calculating eyes while the rest dissolves into striped darkness.
```

---

### 35. `DOUBLE-EXPOSURE-GHOST`
**Surreal Dual-Reality Silhouette Overlay** · *Inspiration: Analog Film Double Exposure*
**Best for:** Haunted trauma, inner Chaos corruption, prophetic visions, character posters.

![DOUBLE-EXPOSURE-GHOST](./assets/presets/35-double-exposure-ghost.jpg)

```text
Artful analog double-exposure composition blending two layered realities cleanly: the stark dark silhouette and profile of [character] anchors the foreground against clean textured negative space, while inside the dark shadow volume of their cloak, torso, and mind seamlessly blooms a second haunting scene—[a burning battlefield / dead twisted forest / looming demonic silhouette / past betrayal]—merging inner psyche and world in one frame.
```

---

### 36. `WATER-SURFACE-SPLIT`
**Half-Above / Half-Below Murky Waterline** · *Inspiration: Split-Dome Underwater & Swamp Horror*
**Best for:** Hidden monsters lurking beneath calm water, drowned ruins, river ambushes.

![WATER-SURFACE-SPLIT](./assets/presets/36-water-surface-split.jpg)

```text
Split-level waterline cross-section shot sliced cleanly across the horizontal midline by a rippling, dark water surface: the upper half reveals a grim, misty night pier, lonely rowboat, or rain-lashed swamp above the surface, while simultaneously the murky lower half submerged beneath the waterline reveals terrifying hidden dread—drowned pale corpses, sunken ruins, or a colossal dark leviathan rising silently from the depths right beneath the boat.
```

---

### 37. `TILT-SHIFT-GOD-BOARD`
**Narrow Focus-Plane Miniature Warboard** · *Inspiration: Tilt-Shift Architectural & War Photography*
**Best for:** Pawns of fate, gods watching mortals fight, chaotic ambushes seen as a grim board game.

![TILT-SHIFT-GOD-BOARD](./assets/presets/37-tilt-shift-god-board.jpg)

```text
High oblique tilt-shift optical perspective (45-degree downward angle): a razor-sharp horizontal plane of focus locks tightly onto a single central strip of mortal struggle—soldiers clashing across a burning bridge or crossroads—while both the upper background and lower foreground melt steeply into heavy optical blur, reducing the brutal battle to tiny doomed pieces on a cruel god's chessboard.
```

---

### 38. `ANAMORPHIC-RAIN-BOKEH`
**2.39:1 Backlit Downpour & Oval Bokeh** · *Inspiration: Classic Anamorphic Neo-Noir (`Blade Runner`, `Se7en`)*
**Best for:** Solitary rain-soaked walks, brooding aftermaths, wet cobblestone standoffs.

![ANAMORPHIC-RAIN-BOKEH](./assets/presets/38-anamorphic-rain-bokeh.jpg)

```text
Ultra-wide 2.39:1 vintage anamorphic cinema frame in torrential night rain: heavy diagonal rain streaks catch harsh backlighting from distant amber lanterns and fires, melting background lights into signature stretched vertical oval bokeh and subtle horizontal light streaks across wet steel armor, reducing the off-center foreground figure to a glossy, rain-drenched backlit silhouette reflected on mirror-wet cobblestones.
```

---

### 39. `INFRARED-BONE-WOODS`
**Surreal 720nm Inverted Tonal Nightmare** · *Inspiration: Analog Infrared Film (`Wood Effect`)*
**Best for:** Fey/Chaos woods, ghostly dreamworlds, spectral undead marches, mythic dread.

![INFRARED-BONE-WOODS](./assets/presets/39-infrared-bone-woods.jpg)

```text
Surreal inverted-tone infrared film aesthetic (720nm Wood Effect): the open sky and dark river plunge into absolute jet-black void while dense forest canopies, tall grass, and misty foliage glow an eerie, ghostly bone-white and pale silver, isolating one stark pitch-black cloaked silhouette walking through an uncanny, luminous spectral landscape.
```

---

### 40. `WES-PLANIMETRIC-DIORAMA`
**Rigid Symmetrical Dark Storybook Tableau** · *Inspiration: Wes Anderson (`The Grand Budapest Hotel`) Inverted for Grimdark*
**Best for:** Macabre councils, unsettling alchemist laboratories, cult ritual tables, eerie theatrical stillness.

![WES-PLANIMETRIC-DIORAMA](./assets/presets/40-wes-planimetric-diorama.jpg)

```text
Strict planimetric front-on architectural composition (camera perfectly perpendicular to the back wall, zero angled convergence, mathematical left-right symmetry): characters and macabre props (specimen jars, candles, weapons, banners) are arranged in unnervingly precise, balanced theatrical order across a flattened storybook diorama, using rigid symmetry and deadpan stillness to make dark, grotesque details feel deeply unsettling.
```

---

## 🖋️ Tier 6 — All-Time Greatest Manga Masterworks (41–50)

### 41. `FUJIMOTO-DEADPAN-ABYSS`
**Static Symmetrical Lineup in Pitch-Black Void** · *Inspiration: Tatsuki Fujimoto (`Chainsaw Man` — Darkness Devil, `Fire Punch`)*
**Best for:** Eldritch arrival, uncanny stillness, hopeless confrontation with alien/cosmic horror, surreal dread.

![FUJIMOTO-DEADPAN-ABYSS](./assets/presets/41-fujimoto-deadpan-abyss.jpg)

```text
Static, clinical 35mm wide deadpan symmetrical composition inside an infinite, featureless pitch-black void: a perfectly straight horizontal row of identical, motionless, eerily ritualistic figures or severed silhouettes bisects the exact midline of the frame under flat, sterile overhead light, facing one tiny frozen protagonist anchored near the bottom center—zero motion blur, zero heroic posing, maximum uncanny dread.
```

---

### 42. `SAKAMOTO-CLIFF-VERTIGO`
**Sheer Vertical Drop-Off Side-Mount** · *Inspiration: Shin'ichi Sakamoto (`The Climber / Kokou no Hito`, `Innocent`)*
**Best for:** Extreme physical isolation, sheer alpine/tower vertigo, mortal fragility, obsessive ascent.

![SAKAMOTO-CLIFF-VERTIGO](./assets/presets/42-sakamoto-cliff-vertigo.jpg)

```text
Vertigo-inducing 20mm horizontal side-mount perspective suspended in mid-air slightly below a lone figure clinging to a sheer vertical ice, stone, or cathedral wall occupying only the leftmost 25% edge of the frame; the remaining 75% drops away into a dizzying, thousands-of-feet-deep sunlit or mist-choked abyss plunging directly behind their dangling boots and whipping cloak, with stark high-altitude wind light.
```

---

### 43. `SAMURA-BRUSH-CARNAGE`
**Asymmetrical Explosive Dry-Brush Melee Pivot** · *Inspiration: Hiroaki Samura (`Blade of the Immortal`)*
**Best for:** Desperate 1-vs-many swordfight, feral survival chaos, raw kinetic slashing momentum.

![SAMURA-BRUSH-CARNAGE](./assets/presets/43-samura-brush-carnage.jpg)

```text
Off-balance, asymmetrical 24mm melee-pivot frame frozen at the exact split-second of violent collision: 4 to 5 attackers collapse inward from opposing diagonal quadrants around one central whirling combatant, bodies and severed momentum twisting sharply into the extreme foreground corners while explosive diagonal slash-arcs, flying fabric, and spray radiate outward from the central steel clash under harsh overcast contrast.
```

---

### 44. `KUBO-WHITE-VOID-DROP`
**Blinding Pure-White Negative Space Silhouette Drop** · *Inspiration: Tite Kubo (`Bleach`)*
**Best for:** Iconic villain/hero reveal, chilling power flex, stark editorial graphic punch, sudden silence.

![KUBO-WHITE-VOID-DROP](./assets/presets/44-kubo-white-void-drop.jpg)

```text
Ultra-stark editorial graphic-impact framing (35mm low angle) deleting the entire background into 80% blinding, pure-white empty negative space: anchored slightly off-center, a single commanding figure rendered in razor-sharp solid-black silhouette and crisp dark geometry towers upward, their fluttering dark cloak, hair, and extended blade slicing bold angular diagonals across the stark white void.
```

---

### 45. `HAYASHIDA-SLUDGE-ALLEY`
**Controlled Maximalist Industrial Grime Panorama** · *Inspiration: Q Hayashida (`Dorohedoro`, `Dai Dark`)*
**Best for:** Filthy underworld markets, cursed industrial slums, oppressive decaying back-alleys, gritty worldbuilding.

![HAYASHIDA-SLUDGE-ALLEY](./assets/presets/45-hayashida-sludge-alley.jpg)

```text
Ultra-wide 18mm dense maximalist street-level composition packed wall-to-wall across deep foreground, midground, and background planes with dripping rusted pipes, hanging chains, tangled cables, steaming grates, crooked signs, and littered debris; hunched, hulking silhouettes weave through the suffocating industrial clutter beneath flat dingy overcast sky and drifting exhaust steam, maintaining readable focal depth through layered atmospheric haze.
```

---

### 46. `ITO-SPIRAL-HYPNOSIS`
**Obsessive Mathematical Spiral Vortex Composition** · *Inspiration: Junji Ito (`Uzumaki`)*
**Best for:** Creeping madness, cursed town, hypnotic eldritch obsession, reality warping inward.

![ITO-SPIRAL-HYPNOSIS](./assets/presets/46-ito-spiral-hypnosis.jpg)

```text
Hypnotic, obsessively detailed spiral-vortex composition (28mm high oblique angle): every environmental texture—coiling storm clouds, swirling river smoke, curved cobblestone rows, twisted dead branches, and bent bystanders—locks into one relentless logarithmic spiral curving tighter and tighter inward toward a single suffocating dark focal eye off-center, lit with eerie flat pale contrast.
```

---

### 47. `ISHIDA-INK-FRACTURE`
**Psychological Split-Face Ink Shatter Close-Up** · *Inspiration: Sui Ishida (`Tokyo Ghoul`)*
**Best for:** Mental snap, inner monster awakening, unbearable grief or torture, identity breaking apart.

![ISHIDA-INK-FRACTURE](./assets/presets/47-ishida-ink-fracture.jpg)

```text
Tight psychological 85mm close-up splitting the subject's face down an erratic vertical fracture: one half remains razor-sharp, quiet, fragile human realism catching cold directional side-light, while the opposite half disintegrates explosively into raw jagged black ink scratches, drifting ash, negative-space white shards, and violent expressive shadow strokes as their composure shatters.
```

---

### 48. `MURATA-HORIZON-SPLIT`
**Low-Angle Radial Shockwave Tunnel Parting the Sky** · *Inspiration: Yusuke Murata (`One-Punch Man` — Serious Punch cloud split)*
**Best for:** God-tier shockwave, cataclysmic strike, atmospheric pressure tearing the heavens open.

![MURATA-HORIZON-SPLIT](./assets/presets/48-murata-horizon-split.jpg)

```text
Extreme low-angle 14mm wide shockwave-vortex perspective positioned inches above a shattered flat stone causeway directly behind one compact combatant's planted boots, looking straight down a violently hollowed-out cylindrical blast tunnel ripped clean through a colossal wall of dark storm clouds: towering shredded cloud-walls curl inward overhead like a collapsing hurricane cathedral, streaked with razor-sharp radial wind ribbons, flying debris, and blinding incandescent light roaring out of the distant vanishing point while violent blast pressure whips the striker's cloak flat backward—commit to ONE physically coherent altitude (either ground-level looking INTO the radial cloud vortex, OR pure orbital view with zero foreground cliff; never mash both together).
```

---

### 49. `YUKIMURA-SHIELD-WALL-CRUSH`
**Mud-Level Upward Shield-Wall Clash** · *Inspiration: Makoto Yukimura (`Vinland Saga`)*
**Best for:** Grinding medieval warfare, claustrophobic frontline crush, brutal historical realism.

![YUKIMURA-SHIELD-WALL-CRUSH](./assets/presets/49-yukimura-shield-wall-crush.jpg)

```text
Visceral mud-level 24mm upward wide-angle buried inches above churned mud directly at the base of a locked medieval shield wall: looking steeply up past mud-caked boots, splintered painted shields, locked iron rims, and blood-slicked thrusting spears toward screaming, rain-lashed warriors pressed shoulder-to-shoulder against an oppressive iron-grey storm sky.
```

---

### 50. `URASAWA-SHADOW-THRESHOLD`
**Ordinary Hallway Half-Lit Calm Menace** · *Inspiration: Naoki Urasawa (`Monster`, `20th Century Boys`)*
**Best for:** Grounded psychological dread, polite psychopath reveal, quiet manipulation, chilling calm.

![URASAWA-SHADOW-THRESHOLD](./assets/presets/50-urasawa-shadow-threshold.jpg)

```text
Deceptively ordinary, grounded 50mm eye-level thriller composition inside a dim quiet hallway, staircase landing, or paneled room: a crisp vertical doorway jamb, banister, or frosted glass edge slices directly down the midline of an unnervingly calm, politely smiling antagonist, plunging one half of their face into opaque shadow while the single lit eye gazes quietly off-axis with zero melodrama.
```

---

## 🎬 Tier 7 — All-Time Greatest Cinema Masterworks (51–60)

### 51. `DEAKINS-FLARE-RUINS`
**Single Falling Flare Over Midnight Gothic Ruins** · *Inspiration: Roger Deakins (`1917`)*
**Best for:** Nighttime city siege, desperate sprint through burning rubble, apocalyptic night beauty.

![DEAKINS-FLARE-RUINS](./assets/presets/51-deakins-flare-ruins.jpg)

```text
Sweeping 28mm night wide shot inside a pitch-black bombed-out gothic town lit strictly by ONE blinding, incandescent white-amber parachute flare drifting high in the night sky: the single harsh descending overhead light casts colossal, rapidly elongating skeletal shadows of ruined arches and broken beams across rain-slicked cobblestones and drifting smoke as one tiny silhouetted figure sprints across the ruin.
```

---

### 52. `DEAKINS-SICARIO-DUSK`
**Telephoto Ridge Silhouettes Descending Into Pitch Black** · *Inspiration: Roger Deakins (`Sicario`)*
**Best for:** Covert raid, crossing the point of no return, solemn doomed march at twilight.

![DEAKINS-SICARIO-DUSK](./assets/presets/52-deakins-sicario-dusk.jpg)

```text
Compressed 100mm telephoto dusk-horizon shot: a single-file column of armed figures marches diagonally down a steep, razor-sharp pitch-black hillside ridge directly into absolute shadow swallowing the bottom half of the frame, silhouetted purely as crisp ink-black cutouts against a bleeding, deeply saturated burnt-orange-to-violet twilight sky with zero front fill light.
```

---

### 53. `LUBEZKI-BREATH-ON-LENS`
**14mm Ultra-Close Immersive Breath & Mud on Glass** · *Inspiration: Emmanuel Lubezki (`The Revenant`, `Children of Men`)*
**Best for:** Raw survival desperation, freezing brutal melee, zero barrier between viewer and carnage.

![LUBEZKI-BREATH-ON-LENS](./assets/presets/53-lubezki-breath-on-lens.jpg)

```text
Hyper-immersive handheld 14mm ultra-wide close-up placed barely 15 centimeters from a gasping, blood-streaked, frost-rimed face off-center in the foreground: warm vaporized breath condensation, tiny rain droplets, and mud speckles cling physically to the front glass of the lens while chaotic, brutal wilderness combat unfolds simultaneously in razor-sharp deep focus across the winter forest behind.
```

---

### 54. `TARKOVSKY-FLOODED-ROOM`
**Rain Falling Inside Flooded Mirror Sanctuary** · *Inspiration: Andrei Tarkovsky (`Stalker`, `Mirror`)*
**Best for:** Haunting spiritual grief, ruined holy ground, dreamlike poetic melancholy, time standing still.

![TARKOVSKY-FLOODED-ROOM](./assets/presets/54-tarkovsky-flooded-room.jpg)

```text
Static, meditative 35mm wide tableau inside a crumbling stone sanctuary flooded ankle-deep with still, pitch-black mirror-water reflecting a pale overcast sky through a collapsed roof: fine rain falls steadily directly INSIDE the ruined chamber, peppering the dark water with concentric ripples around one motionless solitary figure standing beside mossy masonry and drifting mist.
```

---

### 55. `BERGMAN-PERSONA-DUALITY`
**Stark Monochrome Frontal-Plus-Profile Double Portrait** · *Inspiration: Ingmar Bergman & Sven Nykvist (`Persona`)*
**Best for:** Split identity, twin/doppelgänger dread, intimate psychological domination, parasite mind.

![BERGMAN-PERSONA-DUALITY](./assets/presets/55-bergman-persona-duality.jpg)

```text
Stark, surgical high-contrast monochrome 85mm intimate close-up double-portrait against a flat shadow void: the foreground subject stares straight frontal into the lens with half their face plunged in crisp velvet shadow, while a second figure stands inches behind them in razor-sharp side profile so their silhouettes, cheekbones, and shadows overlap into one haunting, merged dual-identity frame.
```

---

### 56. `STORARO-APOCALYPSE-RIVER`
**Eyes-Only Emerging Above Black Fire-Lit Mirror Water** · *Inspiration: Vittorio Storaro & Francis Ford Coppola (`Apocalypse Now`)*
**Best for:** Silent assassination approach, predator rising from darkness, primal river horror.

![STORARO-APOCALYPSE-RIVER](./assets/presets/56-storaro-apocalypse-river.jpg)

```text
Waterline 50mm predator close-up skimming flat along a pitch-black glass-smooth river at night: ONLY the mud-and-ash-smeared eyes, furrowed brow, and crown of a silent warrior rise barely inches above the dark mirror surface, while the black water below reflects flickering orange firelight, drifting swamp haze, and glowing embers from the burning shore ahead.
```

---

### 57. `BONG-STAIRS-HIERARCHY`
**Architectural Vertical Class & Power Split** · *Inspiration: Bong Joon-ho (`Parasite`)*
**Best for:** Oppressive power imbalance, master vs prisoner, dungeon-to-throne hierarchy, trapped rage.

![BONG-STAIRS-HIERARCHY](./assets/presets/57-bong-stairs-hierarchy.jpg)

```text
Precision-blocked 28mm wide architectural interior sliced diagonally by a towering stone staircase or stark vertical level change: trapped in cramped, damp, low-ceilinged greenish shadow at the bottom third stands the ragged desperate subordinate, while high above in the luminous, spacious upper frame an immaculate, untouchable power figure looks coldly down along the rigid diagonal barrier separating their worlds.
```

---

### 58. `NOLAN-FOLDING-CITY`
**90-Degree Gravity-Defying Folding Street Horizon** · *Inspiration: Christopher Nolan (`Inception`)*
**Best for:** Warp/Chaos reality folding, dreamscape collapse, arcane cataclysm, impossible architecture.

![NOLAN-FOLDING-CITY](./assets/presets/58-nolan-folding-city.jpg)

```text
Mind-bending 18mm ultra-wide surreal architectural perspective: an ordinary cobblestone street extending straight ahead from beneath the viewer smoothly curves 90 degrees upward into the sky like a giant rolling wave, folding entire blocks of crooked houses, gothic arches, and spires into an inverted vertical city wall looming directly overhead above one tiny motionless foreground silhouette.
```

---

### 59. `FINCHER-FLASHLIGHT-CONE`
**85% Pitch-Black Void Sliced by One Dusty Light Cone** · *Inspiration: David Fincher (`Se7en`, `Zodiac`)*
**Best for:** Forensic horror discovery, catacomb investigation, creeping unseen predator, claustrophobic dread.

![FINCHER-FLASHLIGHT-CONE](./assets/presets/59-fincher-flashlight-cone.jpg)

```text
Suffocating, ultra-dark 35mm investigative frame where 85% of the canvas dissolves into impenetrable pitch-black void: ONE narrow, razor-sharp volumetric cone of light from a shuttered iron lantern or flashlight slices diagonally through heavy hanging dust motes and damp basement air, illuminating ONLY a single horrifying detail, bloodstained clue, or half-glimpsed lurking silhouette at the beam's tip.
```

---

### 60. `SCOTT-WHEAT-HAND-GRACE`
**Waist-Height Gliding Hand Grazing Tall Sunlit Field** · *Inspiration: Ridley Scott (`Gladiator`)*
**Best for:** Bittersweet afterlife/homecoming, quiet mourning after war, fleeting peace before death.

![SCOTT-WHEAT-HAND-GRACE](./assets/presets/60-scott-wheat-hand-grace.jpg)

```text
Poetic waist-height 50mm shallow-depth-of-field tracking frame positioned tightly behind a scarred, weathered or armored hand drifting gently through the tips of tall swaying golden wheat or pale ash-reeds: soft late-afternoon low-sun backlight turns the waving stalks and floating pollen luminous gold against a misty distant horizon, leaving the distant home or battlefield gently out of focus.
```

---

## 🛠️ Repository Structure & Adding New Presets

```text
wh-camera/
├── SKILL.md                          # Core Antigravity skill rules & quick index
├── README.md                         # Visual showcase of all presets (this file)
├── references/
│   ├── presets.md                    # All 60 named presets & prompt modules
│   ├── camera-arsenal.md             # 20 raw camera & optical mechanics
│   └── lighting-and-exposure.md      # Anti-AI exposure & KBashed stress tests
├── assets/presets/                   # 16:9 showcase images for all 60 presets (01..60)
└── scripts/
    └── install-skill.sh              # One-command install to ~/.gemini/config/skills/wh-camera
```

### Rule for Adding New Presets (Enforced in `SKILL.md`)
Every new preset added to `wh-camera` **must** include:
1. Definition + copy-paste prompt module in `references/presets.md` and index entry in `SKILL.md`.
2. A dedicated 16:9 visual showcase image in `assets/presets/<NN>-<preset-slug>.jpg`.
3. A documented showcase section with embedded image in `README.md`.
4. Sync to `~/.gemini/config/skills/wh-camera` + `~/dotfiles/sync.sh --only antigravity`, followed by commit & push.
