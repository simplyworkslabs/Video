# CODEX MASTER PRODUCTION PROMPT — EPISODE 60

## Season 6 — Architectural Icons of the World | Basílica de la Sagrada Família, Barcelona, Spain

**Execution target:** Codex GPT-6.2 Sol, High reasoning effort. **Primary outcome:** six independently localized 179-second cinematic YouTube Shorts. Execute this as a full production assignment, not a script-only task. Historical correctness, traceable original assets and frame-accurate delivery are release gates.

## 1. Immutable production contract

- Export EN, ZH-CN, DE-DE, ES-419, PT-BR, RU-RU as six separate final videos, not one subtitled version. Each must have its own speech recording, subtitle track, localized opening/end graphics, thumbnail, title, description, tags, hashtags, pinned comment and QA evidence.

- 1080×1920 progressive 9:16, constant 30 fps, exactly 5,370 frames, 179.000 seconds. All audio 48 kHz; target around -14 LUFS integrated and ≤ -1 dBTP. Export H.264 MP4 with AAC and optional archival masters. Verify decoded frame count and actual presentation duration; do not rely only on metadata.

- LOCKED: 26 shots, six narrative parts: Hook shot 1 (0–3); Mystery shots 2–4 (3–18); Sensory Showcase shots 5–12 (18–70); Human Layer shots 13–16 (70–100); Hidden Side / Peak shots 17–22 (100–136); Legacy / Closing shots 23–26 (136–179). Note this preserves the established timing grid and the second climax 124–136; do not reinterpret six-part boundaries from labels.

- FIRST REVEAL 00:18–00:25 (shot 5); SECOND CLIMAX 02:04–02:16 (shots 21–22). These are emotionally and visually distinct set pieces. No extra cuts; internal transitions can be continuous if legible and truthful.

- All picture assets must be **100% newly AI-generated** for this production, including backgrounds, matte paintings, models, simulated historical reconstructions, textures, and thumbnails. Never use stock, webcams, downloaded photographs, web images, existing documentary clips, scraped artwork, or copyright-encumbered imagery as output. Historical reference materials may be consulted for research but may not be copied into finished visuals. Log model/tool, prompts, seeds when supported, generation dates, licensing/terms, and output hashes. Do not claim ownership or commercial rights without checking actual provider terms.

- Preserve real Barcelona geography and verified building state. Avoid representing speculative future completion as present fact. Any historical workshop or past-building depiction must have localized on-screen label “AI historical reconstruction” / equivalent. Any hypothetical geometry must be explicitly labeled “architectural visualization”. No forged archival imagery or fabricated quotes.

- Scripts are full editorial drafts; retain narrative claims but adapt pacing after actual native-speaker recording. If a line cannot fit, rewrite semantically in that language and document the change. Never time-stretch unnaturally. Do not trim locked visual duration.

## 2. Research and architectural verification brief

- Official name: Basílica de la Sagrada Família (Temple Expiatori de la Sagrada Família), Barcelona, Catalonia, Spain. Construction began in 1882 under architect Francisco de Paula del Villar; Antoni Gaudí took over in 1883 and radically developed the design. Avoid claiming Gaudí originated the project or that he personally designed every later element.

- Gaudí died in 1926. Construction continued over generations and experienced interruptions and design evolution. Verify current completion status, tower counts, dates, and access arrangements from the official basilica site **at production time**. Do not hard-code 2026 milestone or completion forecast as an accomplished fact. If present-day visuals cannot be verified, avoid a date-specific depiction and use an explicitly labeled artistic visualization.

- The Nativity façade, crypt, and Gaudí work are part of UNESCO World Heritage property “Works of Antoni Gaudí”; do **not** assert the entire basilica is inscribed as a standalone UNESCO property. Verify exact UNESCO component description. Nativity façade focuses on birth and life; Passion façade on suffering and death; Glory façade is an ongoing/planned component. Sculptural authorship and eras differ: Josep Maria Subirachs is especially associated with the Passion façade sculpture; avoid assigning all carvings to Gaudí.

- Interior: tree-like branching columns, geometric vaulting, carefully planned colored light and stained glass. Avoid falsely calling the columns literally living trees or suggesting arbitrary fantasy structures. Research Gaudí’s use of ruled geometries, catenary-related design and structural models; avoid simplistic claims that every element follows one formula.

- Credible primary sources to consult: official Sagrada Família website https://sagradafamilia.org/ ; UNESCO World Heritage Centre https://whc.unesco.org/en/list/320/ ; Barcelona official tourism / municipal heritage pages; peer-reviewed or authoritative Gaudí scholarship. Codex must fetch and record actual pages and access dates. These are research starting points, **not** assertions of live verification.

- Create `research/fact_register.csv` with columns claim_id, spoken_claim, locale, authoritative_source_url, publisher, accessed_utc, evidence_excerpt, certainty, status, corrective_action. Every concrete fact in every narration must have evidence; for disputed details find two independent sources or omit. Add `research/architecture_reference_map.md` documenting façade, interior, skyline and historical-era constraints. No invented source URLs, quotes or approvals.

## 3. Global cinematic art direction

Tone: awe → curiosity → intimate human craftsmanship → reflective transcendence. Premium documentary realism, not fantasy. Palette: warm honey-colored stone, deep shadow, natural green, stained-glass amber/blue, restrained twilight gold. Lenses 18–100mm equivalent, physically plausible perspective, natural atmospheric haze, motivated camera movement, restrained depth of field. Barcelona streets and city grid must be credible. No Gothic-cathedral substitutions, no impossible Gaudí ornament, no extra spires, no text hallucinations, no fake plaques, no generated watermarks, no overly saturated rainbow interiors. 9:16 center-safe with all key subjects inside inner 85%; subtitle safe lower 18% kept uncluttered. For every shot generate clean plate, motion-ready version, depth/mask if useful, 2 alternate takes and QA contact sheet. If a generator cannot hold architectural geometry during motion, prefer 2.5D parallax over morphing.

## 4. Locked 26-shot timeline and individual generation prompts

### SHOT 01 | 00:00–00:03 | frames 0–89 inclusive | 3s | Hook

**Standalone original AI image/video prompt:** Darkness, then a single shaft of amber light moves across carved stone as though a forest were waking. **Composition and camera:** Extreme macro, 85mm, slow lateral slider; reveal a carved plant motif only; do not imply a real interior sculpture where none exists. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** The first sound is breath, then a faint original organ-like chord. **Editorial intent:** A building that seems to grow.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_01_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 02 | 00:03–00:08 | frames 90–239 inclusive | 5s | Mystery

**Standalone original AI image/video prompt:** Barcelona street-level silhouette of the basilica, towers emerging between real Eixample blocks. **Composition and camera:** 35mm pedestrian-height dolly, careful actual street geometry and skyline; dawn haze. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Low city ambience, no crowds or traffic stock. **Editorial intent:** In Barcelona, stone reaches for the sky.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_02_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 03 | 00:08–00:13 | frames 240–389 inclusive | 5s | Mystery

**Standalone original AI image/video prompt:** Close on irregular stone surfaces and botanical carvings on Nativity façade. **Composition and camera:** 100mm macro; authentic sculptural program, no invented faces or inscriptions. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Stone texture foley. **Editorial intent:** Every surface hides a story.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_03_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 04 | 00:13–00:18 | frames 390–539 inclusive | 5s | Mystery

**Standalone original AI image/video prompt:** Camera travels beneath a dark architectural arch toward bright exterior. **Composition and camera:** 24mm gimbal; realistic exposure adaptation, maintain genuine façade proportions. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Orchestral intake, hold tension. **Editorial intent:** But this is no ordinary church.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_04_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 05 | 00:18–00:25 | frames 540–749 inclusive | 7s | REVEAL ONE

**Standalone original AI image/video prompt:** FIRST REVEAL: majestic upward aerial-style rise reveals full basilica and its distinctive spires against Barcelona. **Composition and camera:** Original photoreal CGI/AI synthesis anchored to verified current construction state; 18mm wide, slow rise, sun from east; no fictional completed towers. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Full original orchestra enters at frame 540. **Editorial intent:** This is the Sagrada Família.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_05_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

**MANDATORY REVEAL:** exact 00:18–00:25; open from restrained shadow into wide luminous reveal, with a coherent orchestra expansion. Architectural form must match the documented build state, not an imagined fully completed design.

### SHOT 06 | 00:25–00:31 | frames 750–929 inclusive | 6s | Showcase

**Standalone original AI image/video prompt:** Gaudí-era Barcelona workshop circa early twentieth century, drafting tools and natural specimens on table. **Composition and camera:** Period reconstruction: historically plausible wood furniture, hand drawings without fake readable archival text, no likeness of Gaudí. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Pencil, paper, warm strings. **Editorial intent:** Antoni Gaudí devoted his final years to its design.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_06_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 07 | 00:31–00:37 | frames 930–1109 inclusive | 6s | Showcase

**Standalone original AI image/video prompt:** Visualized architectural model: columns branching like trees, from natural form to engineered structure. **Composition and camera:** Controlled match cut from real tree branching to correctly proportioned interior columns; never imply biological growth is literal. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Woodwind ascent. **Editorial intent:** He studied nature for structural ideas.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_07_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 08 | 00:37–00:44 | frames 1110–1319 inclusive | 7s | Showcase

**Standalone original AI image/video prompt:** Nativity façade in warm light: dense sculptural figures and life motifs. **Composition and camera:** Architecture-accurate geometry, slow tilt along façade; no synthetic scripture text. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Bright bells sparingly. **Editorial intent:** The Nativity façade celebrates life in intricate stone.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_08_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 09 | 00:44–00:50 | frames 1320–1499 inclusive | 6s | Showcase

**Standalone original AI image/video prompt:** Close study of Nativity façade sculptural surfaces and towers. **Composition and camera:** Telephoto perspective with authentic stone weathering, no symmetrical fantasy. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Gentle ambience. **Editorial intent:** Its towers turn architecture into sculpture.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_09_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 10 | 00:50–00:57 | frames 1500–1709 inclusive | 7s | Showcase

**Standalone original AI image/video prompt:** Passion façade: stark angular figures and severe sculptural language. **Composition and camera:** Slow lateral tracking; identify Subirachs-era sculptural language correctly, avoid reproducing third-party close-up photographs. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Music becomes spare and percussive. **Editorial intent:** The Passion façade tells a far more austere story.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_10_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 11 | 00:57–01:03 | frames 1710–1889 inclusive | 6s | Showcase

**Standalone original AI image/video prompt:** Glory façade construction context: distinguish planned, unfinished and extant elements. **Composition and camera:** Wide contextual composition with construction elements as of verified date; no falsely completed façade. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Restrained mechanical ambience. **Editorial intent:** And other parts of the vision remain unfinished.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_11_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 12 | 01:03–01:10 | frames 1890–2099 inclusive | 7s | Showcase

**Standalone original AI image/video prompt:** Interior forest of branching columns seen from nave center. **Composition and camera:** Architecturally faithful, symmetry disciplined, lens distortion controlled, true height ratios. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Music opens into spacious sustained tones. **Editorial intent:** Inside, columns branch like a forest.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_12_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 13 | 01:10–01:17 | frames 2100–2309 inclusive | 7s | Human

**Standalone original AI image/video prompt:** Interior stained-glass light falls across columns in warm and cool gradients. **Composition and camera:** Slow dolly; realistic colored light, avoid rainbow beams unsupported by window placement. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Air and delicate harp. **Editorial intent:** Stained glass turns daylight into color.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_13_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 14 | 01:17–01:25 | frames 2310–2549 inclusive | 8s | Human

**Standalone original AI image/video prompt:** Visitors stand small beneath immense vaults, no recognizable individuals. **Composition and camera:** Original anonymous figures with realistic scale and respectful behavior, no posed worship spectacle. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Quiet footsteps. **Editorial intent:** Visitors become tiny beneath the soaring vaults.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_14_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 15 | 01:25–01:32 | frames 2550–2759 inclusive | 7s | Human

**Standalone original AI image/video prompt:** Stone workers and craftsperson hands fitting material in contemporary workshop. **Composition and camera:** Clearly illustrative reconstruction, accurate tools and PPE for modern work, no invented branded gear. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Tactile tools. **Editorial intent:** Generations of craftspeople have carried the work forward.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_15_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 16 | 01:32–01:40 | frames 2760–2999 inclusive | 8s | Human

**Standalone original AI image/video prompt:** An architectural drawing and digital geometric model overlay a stone detail. **Composition and camera:** Overlay marked explanatory graphic, not passed off as Gaudí original drawing; geometric construction credible. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Subtle pulse. **Editorial intent:** Geometry and new technologies help translate complex forms.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_16_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 17 | 01:40–01:47 | frames 3000–3209 inclusive | 7s | Hidden

**Standalone original AI image/video prompt:** Gaudí-era workshop transitions into current construction workspace. **Composition and camera:** Period-correct clothing and tools on one side, contemporary engineering tools on other, editorial split transition. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Time motif in strings. **Editorial intent:** Gaudí died in 1926, before the basilica was complete.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_17_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 18 | 01:47–01:54 | frames 3210–3419 inclusive | 7s | Hidden

**Standalone original AI image/video prompt:** View from beneath vault toward hyperboloid skylight and branching columns. **Composition and camera:** Actual structural vocabulary; no fantasy honeycomb, no invented dome. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Ambient reverberation. **Editorial intent:** Yet the structure continues to rise around his ideas.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_18_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 19 | 01:54–02:00 | frames 3420–3599 inclusive | 6s | Hidden

**Standalone original AI image/video prompt:** Nativity façade UNESCO-recognized section with close contextual architecture. **Composition and camera:** Visual emphasis on authentic façade and crypt connection; precise heritage wording. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Measured contemplative score. **Editorial intent:** The Nativity façade and crypt are part of a UNESCO listing.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_19_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 20 | 02:00–02:04 | frames 3600–3719 inclusive | 4s | Hidden

**Standalone original AI image/video prompt:** Empty pew and reflected light: passage of time suggested without fictitious events. **Composition and camera:** Slow lockoff; no invented relics or symbolic props. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Drop to near silence. **Editorial intent:** A century can pass. The dream can remain.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_20_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 21 | 02:04–02:10 | frames 3720–3899 inclusive | 6s | CLIMAX A

**Standalone original AI image/video prompt:** SECOND CLIMAX PART A: Gaudí-era drawing lines morph into columns, arches and vaults in accurate stages. **Composition and camera:** Seamless architectural match; 1900s construction context distinct from contemporary building, transparent illustrative reconstruction label. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Orchestra builds; no hard cuts. **Editorial intent:** From sketches and stone to a forest of columns,

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_21_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

**MANDATORY SECOND CLIMAX:** shot 21 and 22 together occupy exactly 02:04–02:16; architecturally meaningful time-transformation, no fabricated archival footage, coherent visual grammar and emotional score apex. Keep one numbered cut between shots 21 and 22 only.

### SHOT 22 | 02:10–02:16 | frames 3900–4079 inclusive | 6s | CLIMAX B

**Standalone original AI image/video prompt:** SECOND CLIMAX PART B: camera rises through nave into sunlit architectural canopy, ending on basilica exterior. **Composition and camera:** Continuous camera illusion, physically plausible interior path with editorial transition clearly artistic, no impossible literal roof penetration shown as real footage. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Emotional musical apex then decay. **Editorial intent:** one vision keeps taking shape across generations.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_22_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

**MANDATORY SECOND CLIMAX:** shot 21 and 22 together occupy exactly 02:04–02:16; architecturally meaningful time-transformation, no fabricated archival footage, coherent visual grammar and emotional score apex. Keep one numbered cut between shots 21 and 22 only.

### SHOT 23 | 02:16–02:23 | frames 4080–4289 inclusive | 7s | Legacy

**Standalone original AI image/video prompt:** Present-day basilica within Barcelona city grid, surrounding streets and scale. **Composition and camera:** High-angle view with accurate Eixample context, no false ocean proximity. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Warm returning theme. **Editorial intent:** Today it is inseparable from Barcelona’s skyline.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_23_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 24 | 02:23–02:31 | frames 4290–4529 inclusive | 8s | Legacy

**Standalone original AI image/video prompt:** Quiet upward gaze from public plaza toward towers and sky. **Composition and camera:** Public viewpoint grounded in actual access and spatial relationships. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Soft human-scale ambience. **Editorial intent:** And still, its story is being written.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_24_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 25 | 02:31–02:45 | frames 4530–4949 inclusive | 14s | Legacy

**Standalone original AI image/video prompt:** Evening exterior, warm interior illumination and stone reliefs; thoughtful contemplation. **Composition and camera:** No claim of nighttime access or lighting scheme without research; gentle static-to-slow push. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Narration resolves, no fake applause. **Editorial intent:** This is more than a monument to one architect. It is a collaboration across time, between faith, craftsmanship, mathematics and imagination.

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_25_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

### SHOT 26 | 02:45–02:59 | frames 4950–5369 inclusive | 14s | Closing

**Standalone original AI image/video prompt:** Final sunrise/sunset composition: basilica and Barcelona, leave clean title-safe sky. **Composition and camera:** Verified present-day tower silhouette, no projected future completion; slow fade to dark, end card in localized text. Produce a high-detail vertical 9:16 original cinematic architectural image and coherent motion sequence; photorealistic materials, plausible shadows, true human scale, authentic site geometry; avoid any text baked into images. **Sound cue:** Final resolved chord, end precisely at 179.000s. **Editorial intent:** The Sagrada Família asks a rare question: what can we build when we think beyond our own lifetime?

**Continuity/negative prompt:** Match neighboring shot’s sun direction, structural placement, material aging and period. No copied photography, no stock, no fantastical additions, no watermarks, no modern objects in historical reconstruction, no false claims of authenticity. Review architectural fidelity against sourced reference diagrams before final render. **Deliverables:** `shot_26_master`, clean plate, source prompt/seed, original asset manifest entry, approved motion pass.

## 5. Complete localized narration drafts — 26 lines per language

**Timing convention:** Each numbered line corresponds to the exact numbered shot above, and must be recorded to fit its time slot. A line can finish early to allow music, especially shots 25–26. The voice director must listen for idiomatic naturalness and pace in each locale. Pronunciation review: Catalan names, Gaudí, Sagrada Família, Nativity/Passion/Glory façade, UNESCO; do not force Anglicized pronunciations in other languages. Preserve diacritics, Cyrillic and CJK characters end-to-end as UTF-8. Localize numerals naturally. Avoid unsupported “completed in 2026” language.

### EN — complete narration script

01. A building that seems to grow.

02. In Barcelona, stone reaches for the sky.

03. Every surface hides a story.

04. But this is no ordinary church.

05. This is the Sagrada Família.

06. Antoni Gaudí devoted his final years to its design.

07. He studied nature for structural ideas.

08. The Nativity façade celebrates life in intricate stone.

09. Its towers turn architecture into sculpture.

10. The Passion façade tells a far more austere story.

11. And other parts of the vision remain unfinished.

12. Inside, columns branch like a forest.

13. Stained glass turns daylight into color.

14. Visitors become tiny beneath the soaring vaults.

15. Generations of craftspeople have carried the work forward.

16. Geometry and new technologies help translate complex forms.

17. Gaudí died in 1926, before the basilica was complete.

18. Yet the structure continues to rise around his ideas.

19. The Nativity façade and crypt are part of a UNESCO listing.

20. A century can pass. The dream can remain.

21. From sketches and stone to a forest of columns,

22. one vision keeps taking shape across generations.

23. Today it is inseparable from Barcelona’s skyline.

24. And still, its story is being written.

25. This is more than a monument to one architect. It is a collaboration across time, between faith, craftsmanship, mathematics and imagination.

26. The Sagrada Família asks a rare question: what can we build when we think beyond our own lifetime?

**EN recording notes:** Record by a fluent native speaker, expressive but credible, warm curiosity at 0–18, expansive reveal at 18–25, measured detail at 25–70, intimate human register at 70–100, reflective build at 100–124, heightened but controlled climax at 124–136, graceful closing at 136–179. Allow air after important statements; never accelerate speech beyond comfortable comprehension. Deliver individual WAV lines and full continuous master, with take selection and pronunciation notes.

### ZH-CN — complete narration script

01. 一座仿佛在生长的建筑。

02. 在巴塞罗那，石头向天空伸展。

03. 每一处表面都藏着故事。

04. 但这绝非普通的教堂。

05. 这就是圣家堂。

06. 安东尼·高迪将生命的最后岁月献给了它的设计。

07. 他从自然界寻找结构灵感。

08. 诞生立面以精细石雕歌颂生命。

09. 高塔让建筑本身成为雕塑。

10. 受难立面则讲述更为凝重的故事。

11. 而宏伟构想仍有部分尚未完成。

12. 走进内部，立柱如树木般分枝。

13. 彩色玻璃将日光化作斑斓色彩。

14. 在高耸的穹顶下，游客显得格外渺小。

15. 一代代工匠接续着这项工程。

16. 几何学与新技术帮助实现复杂的形态。

17. 一九二六年高迪去世时，圣家堂尚未竣工。

18. 但他的理念仍在建筑中不断延伸。

19. 诞生立面和地下圣堂被列入联合国教科文组织相关世界遗产。

20. 百年流逝，梦想依然延续。

21. 从草图与石材，到森林般的立柱，

22. 同一个构想，跨越世代逐渐成形。

23. 今天，它已是巴塞罗那天际线的一部分。

24. 而它的故事仍在书写。

25. 这不只是一位建筑师的纪念碑，更是信仰、工艺、数学与想象力跨越时间的合作。

26. 圣家堂向我们提出一个罕见的问题：如果目光超越自己的一生，我们能够创造什么？

**ZH-CN recording notes:** Record by a fluent native speaker, expressive but credible, warm curiosity at 0–18, expansive reveal at 18–25, measured detail at 25–70, intimate human register at 70–100, reflective build at 100–124, heightened but controlled climax at 124–136, graceful closing at 136–179. Allow air after important statements; never accelerate speech beyond comfortable comprehension. Deliver individual WAV lines and full continuous master, with take selection and pronunciation notes.

### DE-DE — complete narration script

01. Ein Bauwerk, das zu wachsen scheint.

02. In Barcelona strebt Stein dem Himmel entgegen.

03. Jede Oberfläche erzählt eine Geschichte.

04. Doch das ist keine gewöhnliche Kirche.

05. Das ist die Sagrada Família.

06. Antoni Gaudí widmete ihr seine letzten Lebensjahre.

07. Er fand konstruktive Ideen in der Natur.

08. Die Geburtsfassade feiert das Leben in kunstvollem Stein.

09. Ihre Türme machen Architektur zur Skulptur.

10. Die Passionsfassade erzählt eine viel strengere Geschichte.

11. Und Teile der Vision sind noch unvollendet.

12. Im Inneren verzweigen sich Säulen wie Bäume.

13. Buntglas verwandelt Tageslicht in Farbe.

14. Unter den hohen Gewölben wirken Menschen winzig.

15. Generationen von Handwerkern führten die Arbeit fort.

16. Geometrie und neue Technik helfen bei komplexen Formen.

17. Gaudí starb 1926, lange vor der Fertigstellung.

18. Doch sein Entwurf wächst weiter in die Höhe.

19. Geburtsfassade und Krypta gehören zu einer UNESCO-Welterbestätte.

20. Ein Jahrhundert vergeht. Der Traum bleibt.

21. Aus Skizzen und Stein entsteht ein Wald aus Säulen.

22. Eine Vision nimmt über Generationen Gestalt an.

23. Heute prägt sie die Skyline von Barcelona.

24. Und ihre Geschichte ist noch nicht zu Ende.

25. Dies ist mehr als das Denkmal eines Architekten: ein Werk über Generationen hinweg, aus Glauben, Handwerk, Mathematik und Fantasie.

26. Die Sagrada Família stellt eine seltene Frage: Was können wir schaffen, wenn wir über unser eigenes Leben hinausdenken?

**DE-DE recording notes:** Record by a fluent native speaker, expressive but credible, warm curiosity at 0–18, expansive reveal at 18–25, measured detail at 25–70, intimate human register at 70–100, reflective build at 100–124, heightened but controlled climax at 124–136, graceful closing at 136–179. Allow air after important statements; never accelerate speech beyond comfortable comprehension. Deliver individual WAV lines and full continuous master, with take selection and pronunciation notes.

### ES-419 — complete narration script

01. Un edificio que parece crecer.

02. En Barcelona, la piedra busca el cielo.

03. Cada superficie guarda una historia.

04. Pero esta no es una iglesia cualquiera.

05. Esta es la Sagrada Família.

06. Antoni Gaudí dedicó sus últimos años a diseñarla.

07. Buscó ideas estructurales en la naturaleza.

08. La fachada del Nacimiento celebra la vida en piedra.

09. Sus torres convierten la arquitectura en escultura.

10. La fachada de la Pasión cuenta una historia más austera.

11. Y parte del proyecto todavía está sin terminar.

12. Adentro, las columnas se ramifican como árboles.

13. Los vitrales transforman la luz en color.

14. Bajo las bóvedas, los visitantes parecen diminutos.

15. Generaciones de artesanos han continuado la obra.

16. La geometría y nuevas tecnologías ayudan a crear formas complejas.

17. Gaudí murió en 1926, antes de verla terminada.

18. Pero su visión sigue tomando altura.

19. La fachada del Nacimiento y la cripta integran un sitio de la UNESCO.

20. Pasa un siglo. El sueño permanece.

21. De los bocetos y la piedra nace un bosque de columnas.

22. Una visión sigue tomando forma entre generaciones.

23. Hoy es parte inseparable del paisaje de Barcelona.

24. Y su historia todavía se está escribiendo.

25. Es más que un monumento a un arquitecto: una colaboración entre generaciones, fe, oficio, matemáticas e imaginación.

26. La Sagrada Família plantea una pregunta extraordinaria: ¿qué podemos construir si pensamos más allá de nuestra propia vida?

**ES-419 recording notes:** Record by a fluent native speaker, expressive but credible, warm curiosity at 0–18, expansive reveal at 18–25, measured detail at 25–70, intimate human register at 70–100, reflective build at 100–124, heightened but controlled climax at 124–136, graceful closing at 136–179. Allow air after important statements; never accelerate speech beyond comfortable comprehension. Deliver individual WAV lines and full continuous master, with take selection and pronunciation notes.

### PT-BR — complete narration script

01. Uma construção que parece crescer.

02. Em Barcelona, a pedra busca o céu.

03. Cada superfície guarda uma história.

04. Mas esta não é uma igreja comum.

05. Esta é a Sagrada Família.

06. Antoni Gaudí dedicou seus últimos anos ao projeto.

07. Ele buscava ideias estruturais na natureza.

08. A fachada da Natividade celebra a vida em pedra.

09. Suas torres transformam arquitetura em escultura.

10. A fachada da Paixão conta uma história mais austera.

11. E partes do projeto ainda não foram concluídas.

12. Por dentro, as colunas se ramificam como árvores.

13. Vitrais transformam a luz do dia em cor.

14. Sob as abóbadas, os visitantes parecem minúsculos.

15. Gerações de artesãos deram continuidade à obra.

16. Geometria e novas tecnologias ajudam a criar formas complexas.

17. Gaudí morreu em 1926, antes de ver a obra concluída.

18. Mas sua visão continua ganhando altura.

19. A fachada da Natividade e a cripta integram um sítio da UNESCO.

20. Um século passa. O sonho permanece.

21. De desenhos e pedras nasce uma floresta de colunas.

22. Uma visão ganha forma ao longo das gerações.

23. Hoje ela é parte da paisagem de Barcelona.

24. E sua história ainda está sendo escrita.

25. Mais que um monumento a um arquiteto, é uma colaboração entre gerações, fé, ofício, matemática e imaginação.

26. A Sagrada Família faz uma pergunta rara: o que podemos construir quando pensamos além da nossa própria vida?

**PT-BR recording notes:** Record by a fluent native speaker, expressive but credible, warm curiosity at 0–18, expansive reveal at 18–25, measured detail at 25–70, intimate human register at 70–100, reflective build at 100–124, heightened but controlled climax at 124–136, graceful closing at 136–179. Allow air after important statements; never accelerate speech beyond comfortable comprehension. Deliver individual WAV lines and full continuous master, with take selection and pronunciation notes.

### RU-RU — complete narration script

01. Здание, которое словно растёт.

02. В Барселоне камень тянется к небу.

03. Каждая деталь хранит историю.

04. Но это не обычный храм.

05. Это Саграда Фамилия.

06. Антони Гауди посвятил проекту последние годы жизни.

07. Он искал инженерные идеи в природе.

08. Фасад Рождества прославляет жизнь в камне.

09. Башни превращают архитектуру в скульптуру.

10. Фасад Страстей рассказывает более суровую историю.

11. И часть замысла всё ещё не завершена.

12. Внутри колонны ветвятся, словно деревья.

13. Витражи превращают дневной свет в цвет.

14. Под высокими сводами люди кажутся крошечными.

15. Поколения мастеров продолжали эту работу.

16. Геометрия и новые технологии помогают воплощать сложные формы.

17. Гауди умер в 1926 году, не увидев завершения храма.

18. Но его замысел продолжает расти.

19. Фасад Рождества и крипта входят в объект ЮНЕСКО.

20. Проходит век. Мечта остаётся.

21. Из чертежей и камня возникает лес колонн.

22. Один замысел воплощается усилиями поколений.

23. Сегодня храм неотделим от силуэта Барселоны.

24. И его история ещё не закончена.

25. Это больше, чем памятник архитектору: совместный труд поколений, соединяющий веру, мастерство, математику и воображение.

26. Саграда Фамилия задаёт редкий вопрос: что мы способны создать, если думаем дальше собственной жизни?

**RU-RU recording notes:** Record by a fluent native speaker, expressive but credible, warm curiosity at 0–18, expansive reveal at 18–25, measured detail at 25–70, intimate human register at 70–100, reflective build at 100–124, heightened but controlled climax at 124–136, graceful closing at 136–179. Allow air after important statements; never accelerate speech beyond comfortable comprehension. Deliver individual WAV lines and full continuous master, with take selection and pronunciation notes.

## 6. Subtitle and localized typography system

- Generate **six** SRT and ASS subtitle files, plus JSON cue data. Align each word/phrase to actual recorded speech using forced alignment and manual review; do not automatically use shot start as subtitle start. Aim 1–2 lines, max 42 Latin characters per line when feasible, Chinese short balanced lines, Russian line-break review, reading speed appropriate to locale. No captions over critical faces/architecture. Apply accessible high-contrast shadow/outline, not opaque blocks obscuring imagery.

- Localize title cards, reconstruction labels, on-screen annotations and closing invitation. Font families must legally support CJK, Cyrillic and Latin glyphs; license font embedding. No pseudo-Chinese or machine-transliterated signage. All language graphics generated in compositor, never in AI image. Provide burn-in subtitle exports plus clean masters where feasible.

- Suggested opening display: EN “SAGRADA FAMÍLIA / A Dream Beyond One Lifetime”; ZH-CN “圣家堂 / 跨越一生的建筑梦想”; DE-DE “SAGRADA FAMÍLIA / Ein Traum über Generationen”; ES-419 “SAGRADA FAMÍLIA / Un sueño de generaciones”; PT-BR “SAGRADA FAMÍLIA / Um sonho entre gerações”; RU-RU “САГРАДА ФАМИЛИЯ / Мечта сквозь поколения”. Adapt for thumbnail legibility; proper names should be checked by native editors.

## 7. Sound design and original music

- Compose an **original** score with transparent rights ownership or obtain verifiably licensed music with explicit commercial YouTube and derivative permissions. Suggested arc: 0–18 sparse air and low strings; 18–25 brass/string bloom; 25–70 rhythmic sculptural motifs and warm harmonic motion; 70–100 intimate woodwind/piano; 100–124 suspended tension; 124–136 full orchestral apex; 136–179 reflective final chord. Avoid borrowing recognisable melodies or making a track “in the style of” a living composer. Avoid generic faux-Spanish clichés.

- Foley: original or explicitly licensed stone movement, soft city air, footsteps, workshop textures, subtle reverberation. No recorded copyrighted church music or unlicensed performance. Narration intelligibility is paramount. Sidechain duck under VO, eliminate clipping, verify loudness and true peak, ensure clean tail at final frame. Save source/license evidence and cue sheet.

## 8. Metadata package — localized, ready for editorial approval

### EN publishing copy

**YouTube title:** Sagrada Família: The Dream That Outlived Gaudí | 179s

**Description:** Inside Barcelona’s Sagrada Família: Gaudí’s nature-inspired architecture, astonishing stained glass, and a masterpiece carried forward by generations. Historical reconstructions are AI-generated. Include concise factual source links after verified research, music credits if required, AI reconstruction disclosure, and language-appropriate call to action.

**Tags:** Sagrada Familia,Gaudi,Barcelona,architecture,documentary,UNESCO,cathedral design

**Hashtags:** #SagradaFamilia #Gaudi #Barcelona #Architecture #Shorts

**Pinned comment:** Which detail amazes you most: the branching columns or the stained glass?

**Thumbnail prompt (EN):** Original AI-generated 9:16 promotional composition showing a geometrically accurate Sagrada Família exterior in warm golden-hour light and a restrained glimpse of colored interior illumination, strong foreground/background separation, premium documentary color grade, no text generated by model, no falsely finished towers, leave upper 30% clean for manually composited localized text. Thumbnail text derived from title and reviewed for native idiom; render 1280×720 optional landscape variant if channel workflow requires, but do not replace Shorts vertical artwork.

### ZH-CN publishing copy

**YouTube title:** 圣家堂：高迪未竟的百年建筑梦想｜179秒

**Description:** 走进巴塞罗那圣家堂，探索高迪从自然汲取的设计灵感、梦幻彩窗，以及跨越世代的建造故事。历史场景为 AI 重建。 Include concise factual source links after verified research, music credits if required, AI reconstruction disclosure, and language-appropriate call to action.

**Tags:** 圣家堂,高迪,巴塞罗那,建筑,纪录短片,世界遗产

**Hashtags:** #圣家堂 #高迪 #巴塞罗那 #建筑 #Shorts

**Pinned comment:** 你最惊叹的是树状立柱，还是彩色玻璃的光影？

**Thumbnail prompt (ZH-CN):** Original AI-generated 9:16 promotional composition showing a geometrically accurate Sagrada Família exterior in warm golden-hour light and a restrained glimpse of colored interior illumination, strong foreground/background separation, premium documentary color grade, no text generated by model, no falsely finished towers, leave upper 30% clean for manually composited localized text. Thumbnail text derived from title and reviewed for native idiom; render 1280×720 optional landscape variant if channel workflow requires, but do not replace Shorts vertical artwork.

### DE-DE publishing copy

**YouTube title:** Sagrada Família: Gaudís Traum über Generationen | 179 Sek.

**Description:** Entdecke Barcelonas Sagrada Família: Natur als Inspiration, leuchtende Glasfenster und ein Bauwerk über Generationen. Historische Szenen sind KI-Rekonstruktionen. Include concise factual source links after verified research, music credits if required, AI reconstruction disclosure, and language-appropriate call to action.

**Tags:** Sagrada Família,Gaudí,Barcelona,Architektur,Dokumentation,UNESCO

**Hashtags:** #SagradaFamilia #Gaudi #Barcelona #Architektur #Shorts

**Pinned comment:** Was fasziniert dich mehr: die baumartigen Säulen oder das Licht der Glasfenster?

**Thumbnail prompt (DE-DE):** Original AI-generated 9:16 promotional composition showing a geometrically accurate Sagrada Família exterior in warm golden-hour light and a restrained glimpse of colored interior illumination, strong foreground/background separation, premium documentary color grade, no text generated by model, no falsely finished towers, leave upper 30% clean for manually composited localized text. Thumbnail text derived from title and reviewed for native idiom; render 1280×720 optional landscape variant if channel workflow requires, but do not replace Shorts vertical artwork.

### ES-419 publishing copy

**YouTube title:** Sagrada Família: el sueño de Gaudí que sigue vivo | 179 s

**Description:** Descubre la Sagrada Família de Barcelona: arquitectura inspirada en la naturaleza, vitrales y una obra que une generaciones. Las escenas históricas son recreaciones con IA. Include concise factual source links after verified research, music credits if required, AI reconstruction disclosure, and language-appropriate call to action.

**Tags:** Sagrada Familia,Gaudí,Barcelona,arquitectura,documental,UNESCO

**Hashtags:** #SagradaFamilia #Gaudi #Barcelona #Arquitectura #Shorts

**Pinned comment:** ¿Qué te impresiona más: las columnas como árboles o los vitrales?

**Thumbnail prompt (ES-419):** Original AI-generated 9:16 promotional composition showing a geometrically accurate Sagrada Família exterior in warm golden-hour light and a restrained glimpse of colored interior illumination, strong foreground/background separation, premium documentary color grade, no text generated by model, no falsely finished towers, leave upper 30% clean for manually composited localized text. Thumbnail text derived from title and reviewed for native idiom; render 1280×720 optional landscape variant if channel workflow requires, but do not replace Shorts vertical artwork.

### PT-BR publishing copy

**YouTube title:** Sagrada Família: o sonho de Gaudí que atravessa gerações | 179 s

**Description:** Conheça a Sagrada Família de Barcelona: formas inspiradas na natureza, vitrais e uma construção entre gerações. Cenas históricas são recriações com IA. Include concise factual source links after verified research, music credits if required, AI reconstruction disclosure, and language-appropriate call to action.

**Tags:** Sagrada Família,Gaudí,Barcelona,arquitetura,documentário,UNESCO

**Hashtags:** #SagradaFamilia #Gaudi #Barcelona #Arquitetura #Shorts

**Pinned comment:** O que mais impressiona: as colunas em forma de árvores ou os vitrais?

**Thumbnail prompt (PT-BR):** Original AI-generated 9:16 promotional composition showing a geometrically accurate Sagrada Família exterior in warm golden-hour light and a restrained glimpse of colored interior illumination, strong foreground/background separation, premium documentary color grade, no text generated by model, no falsely finished towers, leave upper 30% clean for manually composited localized text. Thumbnail text derived from title and reviewed for native idiom; render 1280×720 optional landscape variant if channel workflow requires, but do not replace Shorts vertical artwork.

### RU-RU publishing copy

**YouTube title:** Саграда Фамилия: мечта Гауди сквозь поколения | 179 сек.

**Description:** Откройте Саграда Фамилия в Барселоне: архитектуру, вдохновлённую природой, витражи и историю нескольких поколений мастеров. Исторические сцены — ИИ-реконструкции. Include concise factual source links after verified research, music credits if required, AI reconstruction disclosure, and language-appropriate call to action.

**Tags:** Саграда Фамилия,Гауди,Барселона,архитектура,документальный фильм,ЮНЕСКО

**Hashtags:** #СаградаФамилия #Гауди #Барселона #Архитектура #Shorts

**Pinned comment:** Что впечатляет сильнее: колонны-деревья или свет витражей?

**Thumbnail prompt (RU-RU):** Original AI-generated 9:16 promotional composition showing a geometrically accurate Sagrada Família exterior in warm golden-hour light and a restrained glimpse of colored interior illumination, strong foreground/background separation, premium documentary color grade, no text generated by model, no falsely finished towers, leave upper 30% clean for manually composited localized text. Thumbnail text derived from title and reviewed for native idiom; render 1280×720 optional landscape variant if channel workflow requires, but do not replace Shorts vertical artwork.

## 9. File structure and build implementation

```text
Episode_60_Sagrada_Familia/
  research/{fact_register.csv,architecture_reference_map.md,sources.md}
  scripts/{EN,ZH-CN,DE-DE,ES-419,PT-BR,RU-RU}.md
  assets/shot_01..shot_26/{prompts,generated,clean,depth,motion,provenance.json}
  audio/{locale}/voice_lines,voice_master.wav,music_master.wav,sfx_master.wav
  subtitles/{locale}.srt,{locale}.ass,{locale}.json
  graphics/{locale}/titles,labels,thumbnail.png
  renders/{locale}/Episode_60_{locale}_179s.mp4
  qa/{locale}/ffprobe.json,framecount.txt,loudness.txt,subtitle_review.md,visual_review.md
  delivery/{metadata_localized.md,credits.md,license_register.csv,manifest.json,final_report.md}
```

- Implement deterministic timeline from frame integer offsets, not floating point second accumulation. For each shot: start_frame = 30×start_second, end_frame_exclusive = 30×end_second. Use the locked timing matrix above; assert sum durations = 5,370 and shots contiguous. Generate motion clips to exact frame counts; render transitions **within** slots rather than adding frames. Voiceover/subtitles must fit slot boundaries; preserve opening/closing music tails.

- Example FFmpeg/ffprobe verification commands (adjust actual paths): `ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,avg_frame_rate,nb_frames -of json final.mp4`; `ffprobe -v error -show_entries format=duration -of json final.mp4`; use decoded frame counting `ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of default=noprint_wrappers=1 final.mp4`. Verify audio duration and sample rate. Do not claim 5,370 frames solely from expected math.

- Audio/video sync: constant 30 fps time base, start PTS zero, ensure exactly 179 seconds of decoded visual frames; AAC encoder padding may alter container duration, so validate presentation timestamps and trim appropriately. Subtitles SRT/ASS must never extend beyond 179.000s. Check safe area on 9:16 mobile crop and avoid flashing frames.

## 10. Mandatory QA and release acceptance criteria

- [ ] Six localized final MP4s exist, each decodes at 1080×1920, constant 30fps, exactly 5,370 frames and 179.000s video presentation.

- [ ] 26 shot slots match locked frame ranges exactly; first reveal 540–749 and climax 3720–4079 inclusive; no unexpected cuts or black frames.

- [ ] Every shot and thumbnail newly AI-generated; manifest records generator/model, prompt, timestamp, license evidence, provenance and hash; no stock/webcam/third-party footage.

- [ ] Historical facts cross-referenced to real sources; no false claims about UNESCO inscription, Gaudí authorship, completion year, current tower count or speculative future architecture.

- [ ] All historical reconstructions visibly and locally disclosed; no generated imagery falsely presented as archive.

- [ ] Six idiomatic native-reviewed scripts and VO masters; no omissions, mistranslations, unnatural speed, or inaccurate pronunciation.

- [ ] Six manually checked subtitle tracks with correct UTF-8, glyph coverage, time alignment, legibility, and no clipping.

- [ ] Six localized thumbnails, titles, descriptions, tags, hashtags and pinned comments, with appropriate source/music/AI disclosure.

- [ ] Music and foley rights documented; mix passes loudness, true-peak, intelligibility and no unintended silence.

- [ ] Visual audit confirms Barcelona skyline, façades, stained glass, branching columns and building status are architecturally credible.

- [ ] Deliver `final_report.md` with per-language checksums, frame counts, timestamps, factual edits, unresolved risks, source citations and explicit pass/fail results.

## 11. Execution order and failure protocol

1. Research official sources and lock factual constraints, especially the building’s **actual current state**; produce source register. 2. Native-language editorial review of all 26 lines × six locales. 3. Generate and inspect 26 original AI visual shot packages plus thumbnails; reject warped architecture. 4. Produce original/licensed audio and six VO recordings. 5. Assemble timeline on exact integer frame boundaries; composite localized graphics and captions. 6. Export six files. 7. Run automated and human QA. 8. Package deliverables, evidence, and manifest. If an external generation, audio or research tool is unavailable, clearly report blocked items and deliver reproducible prompts/configuration; do not invent assets, completed exports, fact-checks, licenses or successful QA.

**Final instruction to Codex:** Produce the full episode independently, preserve this 26-shot 179-second contract, and only mark production complete when all six language versions and QA artifacts truly exist.
