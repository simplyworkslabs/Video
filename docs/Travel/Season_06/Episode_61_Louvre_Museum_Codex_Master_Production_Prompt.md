# CODEX MASTER PRODUCTION PROMPT — EPISODE 61

## Season 6 — Architectural Icons of the World | Musée du Louvre, Paris, France

**Codex configuration:** GPT-6.2 Sol, **High reasoning effort**. Execute a complete production, not merely a planning exercise. Produce six independent YouTube Shorts with verifiable architectural research, original AI imagery, original/localized sound and complete publication packages. Do not declare a deliverable complete unless its real output exists and passes QA.

## 1. Immutable production contract

- Six independently produced localized versions: EN, ZH-CN, DE-DE, ES-419, PT-BR, RU-RU. Each receives native-quality narration, subtitles, all typography, thumbnail, title, description, tags, hashtags, pinned comment, and locale-specific QA. Never merely dub a single unlocalized master without adapting text timing and graphic placement.
- Every final MP4: exactly **179.000 seconds**, **1080×1920**, progressive **30 fps constant**, **5,370 decoded frames**, H.264 video + 48-kHz AAC audio. Target -14 LUFS integrated and maximum -1 dBTP, subject to platform-safe review. Verify frame count via ffprobe AND decoded frames, check first and last PTS, subtitle sync and sound tail. No duplicate/drop frames.
- Six-part established editorial structure: Hook shot 1 (00:00–00:03); Mystery shots 2–4 (00:03–00:18); Sensory/Architectural Showcase shots 5–12 (00:18–01:10); Human Layer shots 13–16 (01:10–01:40); Hidden Side/Peak shots 17–22 (01:40–02:16); Legacy/Closing shots 23–26 (02:16–02:59). Exactly **26 cuts/shots** according to the locked frame grid below.
- **First reveal** 00:18–00:25, shot 5. **Second climax** 02:04–02:16, shots 21–22. Preserve these two distinct emotional peaks and precise timing in all locales.
- **Every final image, clip, texture, graphic background and thumbnail must be generated originally using AI for this project**. Do not reuse downloaded photographs, stock clips, webcams, existing documentaries, archival photographs, museum image downloads, scraped paintings, or unlicensed art. Public historical resources may guide fact-checking, but must not be pasted into output. Avoid exact replication of copyrighted modern art. Generate any depicted artworks as invented, generic, period-plausible compositions rather than copies of museum holdings. Generated text is unreliable: typeset subtitles/titles in compositor, never bake into image-generation prompts.
- All past-era depictions must carry a readable localized **“AI historical reconstruction”** disclosure. Artistic time-lapse transitions must not impersonate authentic archival footage. Historical figures should be anonymous unless specifically researched, and no fabricated archival quotations or misleading fake evidence.
- Research, production and rights logs are mandatory. Treat the narration below as an **editorial draft**, subject to fact-checking and native speaker timing refinement; preserve meaning, do not force impossible speaking rates. Retain 179s duration by using deliberate music/visual breathing space.

## 2. Historical verification and visual truth

Research and cite primary/authoritative sources before asset generation. Starting points (verify live pages and save access dates): **Musée du Louvre** https://www.louvre.fr/en ; **Louvre history** official museum educational pages; **French Ministry of Culture** https://www.culture.gouv.fr/ ; **UNESCO Paris, Banks of the Seine** https://whc.unesco.org/en/list/600/ ; architect I. M. Pei biographical material and authoritative Grand Louvre project documentation. These URLs are leads, not a claim that sources have been checked by this document.

Required fact checks: medieval fortress ordered under **Philip II (Philippe Auguste)** around the late twelfth century; physical remains of medieval Louvre beneath the museum; transition into royal residence over multiple reigns; **Pierre Lescot** and Renaissance reconstruction of parts of Cour Carrée under Francis I and successors; **Grande Galerie** history (avoid claiming all sections belong to a single reign); museum opening in **1793** during the French Revolution; **I. M. Pei** glass pyramid inaugurated **1989** as part of the Grand Louvre reorganization. Avoid claiming all Louvre art was formerly owned by the crown; distinguish royal collections from later acquisitions and contested histories. Do not suggest the museum's entire architecture was built in a single period.

Spatial checks: Louvre on the **right bank of the Seine**; distinguish Cour Carrée, Cour Napoléon, pyramid, Sully/Richelieu/Denon wings and actual Seine-facing elevations; verify exact façade views, pyramid location, glass grid, entrances and circulation; don't confuse the Louvre with the nearby Palais Royal, Tuileries Palace (demolished), Musée d'Orsay or other Parisian landmarks. For medieval shots, label reconstruction and use sources to distinguish surviving excavated remains from hypothesized missing elements. Current exterior shots must match the verified production-date state; do not invent recent alterations.

For the pyramid, avoid repeating unsourced pane counts or dimensions. The historic Louvre palace and Seine riverbanks are within the UNESCO World Heritage property **Paris, Banks of the Seine**; do not falsely present the museum as an individually inscribed standalone UNESCO property. Cite exact designation if used.

Deliver `research/fact_register.csv` (claim_id, exact_claim, locale, source_url, publisher, access_utc, quote_or_summary, confidence, status, correction), `research/period_reference_guide.md`, `research/site_geometry_map.md`, `research/verified_sources.md`, and `research/reconstruction_disclosures.md`. Every factual narration claim must map to a source, and each historical shot to a verified period and confidence rating. Resolve contradictions or rewrite claims before recording. Never fabricate a citation.

## 3. Cinematic language and global art direction

A visual arc of **secrecy → power → public access → bold reinvention → shared heritage**. Premium historically grounded cinematic documentary, not fantasy travel advertising. Palette: limestone ivory, oxidized bronze, antique gold, muted charcoal, restrained cool glass-blue. Camera movement motivated and physically plausible; realistic lensing 18–100mm equivalent, natural atmospheric depth, credible reflections and shadows, Parisian urban geography, 9:16 center-weighted composition. Preserve subtitle-safe lower 18%, title-safe upper 12%, subject-safe central 80%. No surreal floating buildings, invented Louvre wings, fake inscriptions, impossible glass reflections, arbitrary medieval spires, CGI people with distorted faces/hands, generated watermarks or baked-in lettering. Historical clothes, lighting and built environment must be period-specific. For motion instability prefer stable AI-generated stills plus parallax, masks and realistic camera animation rather than morphing façades.

For EACH shot: create one original hero visual, two alternate takes, a clean plate, depth/matte where helpful, an approved motion sequence, a prompt and seed log (when supported), negative prompt, QA still and provenance manifest entry. Use the 26 shot briefs as individually executable generation prompts; do not use a generic repeated prompt in place of their detailed architectural specifics. All shots should have unique compositions and meaningful transitions.

## 4. LOCKED 26-shot timing grid and fully specified AI-generation briefs

Each frame interval is inclusive. Timecode is elapsed video time at 30 fps. Output clips exactly the indicated frame counts. All prompts mean **generate entirely new original visual imagery**, not retrieve or animate existing photos. For each shot, verify period, site orientation, architectural dimensions and human scale against research notes before acceptance.

### SHOT 01 | 00:00–00:03 | frames 0–89 inclusive | 3s | Hook

**Narrative beat:** A fortress beneath the museum.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **A single rough limestone block and defensive masonry emerge from darkness, atmospheric dust, no fake artifact labels**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 90mm macro slow dolly; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** A low stone pulse. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 01 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_01_hero`, `shot_01_alt_a`, `shot_01_alt_b`, `shot_01_clean`, `shot_01_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 02 | 00:03–00:08 | frames 90–239 inclusive | 5s | Mystery

**Narrative beat:** Paris before the palace.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Late twelfth century riverside Paris with plausible Seine banks and medieval city fabric; Louvre defensive perimeter positioned on the right bank, reconstruction labeled**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 35mm crane over rooftops; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Distant city air. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 02 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_02_hero`, `shot_02_alt_a`, `shot_02_alt_b`, `shot_02_clean`, `shot_02_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 03 | 00:08–00:13 | frames 240–389 inclusive | 5s | Mystery

**Narrative beat:** The first defensive wall.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Medieval curtain wall, defensive ditch and circular keep shown as restrained research-led reconstruction; no fantasy battlements**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 50mm lateral move; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Stone footfalls. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 03 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_03_hero`, `shot_03_alt_a`, `shot_03_alt_b`, `shot_03_clean`, `shot_03_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 04 | 00:13–00:18 | frames 390–539 inclusive | 5s | Mystery

**Narrative beat:** Time inside the foundations.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Move from historically reconstructed masonry to documented surviving medieval Louvre foundations via visibly editorial match dissolve**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 24mm descending camera; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Heartbeat-like strings. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 04 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_04_hero`, `shot_04_alt_a`, `shot_04_alt_b`, `shot_04_clean`, `shot_04_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 05 | 00:18–00:25 | frames 540–749 inclusive | 7s | Showcase

**Narrative beat:** FIRST REVEAL: courtyard and pyramid.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **From dark stone arch the camera rises into Cour Napoléon revealing I. M. Pei glass pyramid framed by accurately arranged Louvre wings, contemporary verified geometry, sunrise**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 18mm elevated crane and wide symmetrical reveal; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Orchestra bloom at frame 540. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 05 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_05_hero`, `shot_05_alt_a`, `shot_05_alt_b`, `shot_05_clean`, `shot_05_motion`, generation metadata, reviewer decision and provenance hash.

**REVEAL ONE HARD GATE:** the reveal starts exactly at frame 540 and finishes at frame 749. Build music expansion and camera opening around this interval.

### SHOT 06 | 00:25–00:31 | frames 750–929 inclusive | 6s | Showcase

**Narrative beat:** The palace takes shape.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Cour Carrée façades showing coherent Renaissance Lescot wing with correct architectural orders and sculptural density**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 28mm measured dolly; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Warm strings. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 06 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_06_hero`, `shot_06_alt_a`, `shot_06_alt_b`, `shot_06_clean`, `shot_06_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 07 | 00:31–00:37 | frames 930–1109 inclusive | 6s | Showcase

**Narrative beat:** Renaissance stonework.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Lescot wing sculpted façade, stone ornament and regular window bays; avoid inventing inscriptions or statues**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 85mm architectural detail tilt; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Chisel-like percussive texture. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 07 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_07_hero`, `shot_07_alt_a`, `shot_07_alt_b`, `shot_07_clean`, `shot_07_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 08 | 00:37–00:44 | frames 1110–1319 inclusive | 7s | Showcase

**Narrative beat:** An evolving royal residence.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Careful spatial progression between Louvre palace wings built in different periods, architecture verified against floorplan**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 24mm horizontal crane; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Layered strings. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 08 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_08_hero`, `shot_08_alt_a`, `shot_08_alt_b`, `shot_08_clean`, `shot_08_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 09 | 00:44–00:50 | frames 1320–1499 inclusive | 6s | Showcase

**Narrative beat:** The palace axis.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Cour Carrée aerial with credible quadrangle proportions and axial composition, no invented annexes**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 24mm overhead drop; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Measured brass motif. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 09 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_09_hero`, `shot_09_alt_a`, `shot_09_alt_b`, `shot_09_clean`, `shot_09_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 10 | 00:50–00:57 | frames 1500–1709 inclusive | 7s | Showcase

**Narrative beat:** The Grand Gallery.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Grande Galerie perspective with historically appropriate interior finish selected and documented for the shown period; avoid displaying copyrighted modern artworks**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 28mm steady forward tracking; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Long resonant strings. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 10 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_10_hero`, `shot_10_alt_a`, `shot_10_alt_b`, `shot_10_clean`, `shot_10_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 11 | 00:57–01:03 | frames 1710–1889 inclusive | 6s | Showcase

**Narrative beat:** The palace and the Seine.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Exterior riverside Louvre frontage with actual river orientation and urban skyline, period specified**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 35mm lateral tracking; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Gentle water ambience. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 11 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_11_hero`, `shot_11_alt_a`, `shot_11_alt_b`, `shot_11_clean`, `shot_11_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 12 | 01:03–01:10 | frames 1890–2099 inclusive | 7s | Showcase

**Narrative beat:** A threshold of art.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Public museum doorway transition with non-identifiable generic visitors, period-neutral present-day view**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 50mm forward push; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Music opens softly. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 12 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_12_hero`, `shot_12_alt_a`, `shot_12_alt_b`, `shot_12_clean`, `shot_12_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 13 | 01:10–01:17 | frames 2100–2309 inclusive | 7s | Human Layer

**Narrative beat:** The royal collection.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Historically labeled royal collection setting with period-correct frames and generic original AI-created paintings, no reproductions of known paintings**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 50mm interior glide; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Intimate chamber strings. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 13 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_13_hero`, `shot_13_alt_a`, `shot_13_alt_b`, `shot_13_clean`, `shot_13_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 14 | 01:17–01:25 | frames 2310–2549 inclusive | 8s | Human Layer

**Narrative beat:** Revolution and access.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **1793 public museum opening portrayed through anonymous period-accurate visitors in modest clothing, no invented official proclamation text**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 35mm slow doorway move; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Footsteps, hopeful chord. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 14 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_14_hero`, `shot_14_alt_a`, `shot_14_alt_b`, `shot_14_clean`, `shot_14_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 15 | 01:25–01:32 | frames 2550–2759 inclusive | 7s | Human Layer

**Narrative beat:** A museum for the public.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Architecture of galleries with diverse visitors at human scale, no identifiable real individuals**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 40mm gentle side track; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Soft human ambience. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 15 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_15_hero`, `shot_15_alt_a`, `shot_15_alt_b`, `shot_15_clean`, `shot_15_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 16 | 01:32–01:40 | frames 2760–2999 inclusive | 8s | Human Layer

**Narrative beat:** The hidden foundations today.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Present-day medieval Louvre remains, plausible excavated masonry and walkways, verify public interpretation**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 28mm low steadycam; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Echoing stone room. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 16 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_16_hero`, `shot_16_alt_a`, `shot_16_alt_b`, `shot_16_clean`, `shot_16_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 17 | 01:40–01:47 | frames 3000–3209 inclusive | 7s | Hidden Side / Peak

**Narrative beat:** The modern intervention.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **1980s construction-era conceptual architectural model and geometric study, labeled AI reconstruction, no invented Pei likeness**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 85mm tabletop move; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Tight pulse. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 17 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_17_hero`, `shot_17_alt_a`, `shot_17_alt_b`, `shot_17_clean`, `shot_17_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 18 | 01:47–01:54 | frames 3210–3419 inclusive | 7s | Hidden Side / Peak

**Narrative beat:** The geometry of glass.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Pyramid glass-and-metal grid with correct structural rhythm, no unverified pane count or dimensions**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 70mm reflections close-up; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Light metallic ticks. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 18 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_18_hero`, `shot_18_alt_a`, `shot_18_alt_b`, `shot_18_clean`, `shot_18_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 19 | 01:54–02:00 | frames 3420–3599 inclusive | 6s | Hidden Side / Peak

**Narrative beat:** Old stone and new glass.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Symmetry of pyramid against historic palace; avoid exaggerated size or altered position**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 35mm slow orbit; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Rising harmony. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 19 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_19_hero`, `shot_19_alt_a`, `shot_19_alt_b`, `shot_19_clean`, `shot_19_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 20 | 02:00–02:04 | frames 3600–3719 inclusive | 4s | Hidden Side / Peak

**Narrative beat:** Under the pyramid.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Modern below-grade arrival circulation architecture, only features verified from official museum references**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 24mm descending camera; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Airy reverberation. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 20 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_20_hero`, `shot_20_alt_a`, `shot_20_alt_b`, `shot_20_clean`, `shot_20_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 21 | 02:04–02:10 | frames 3720–3899 inclusive | 6s | Hidden Side / Peak

**Narrative beat:** CLIMAX A: fortress to palace.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Time-transition matched geometry: medieval fortress dissolves into Renaissance and later palace across same Paris footprint; eras clearly labeled, no fabricated documentary footage**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 24mm locked geographic match; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Orchestral crescendo. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 21 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_21_hero`, `shot_21_alt_a`, `shot_21_alt_b`, `shot_21_clean`, `shot_21_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 22 | 02:10–02:16 | frames 3900–4079 inclusive | 6s | Hidden Side / Peak

**Narrative beat:** CLIMAX B: museum to pyramid.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Continue chronological transformation: 1793 museum to 1989 pyramid and contemporary Cour Napoléon; visibly artistic match transition, no fake newsreel**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 18mm soaring crane; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Full emotional orchestral apex. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 22 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_22_hero`, `shot_22_alt_a`, `shot_22_alt_b`, `shot_22_clean`, `shot_22_motion`, generation metadata, reviewer decision and provenance hash.

**CLIMAX TWO HARD GATE:** shots 21–22 occupy frames 3720–4079, exactly 02:04–02:16. Period labels are legible; the time change is artistic, not forged archival footage. Musical peak resolves at frame 4080.

### SHOT 23 | 02:16–02:23 | frames 4080–4289 inclusive | 7s | Legacy / Closing

**Narrative beat:** The living museum.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Present-day exterior public courtyard with plausible visitors, accessible civic space**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 35mm warm evening dolly; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Return of main theme. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 23 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_23_hero`, `shot_23_alt_a`, `shot_23_alt_b`, `shot_23_clean`, `shot_23_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 24 | 02:23–02:31 | frames 4290–4529 inclusive | 8s | Legacy / Closing

**Narrative beat:** Architecture in conversation.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Renaissance façade mirrored in contemporary pyramid glass, reflections physically credible**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 85mm shallow parallax; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Soft harp and strings. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 24 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_24_hero`, `shot_24_alt_a`, `shot_24_alt_b`, `shot_24_clean`, `shot_24_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 25 | 02:31–02:45 | frames 4530–4949 inclusive | 14s | Legacy / Closing

**Narrative beat:** The power of reinvention.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Golden-hour panorama of Louvre palace and pyramid; museum as enduring public institution, leave room for spoken closing**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 28mm slow drift; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Quiet resolving harmony. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 25 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_25_hero`, `shot_25_alt_a`, `shot_25_alt_b`, `shot_25_clean`, `shot_25_motion`, generation metadata, reviewer decision and provenance hash.

### SHOT 26 | 02:45–02:59 | frames 4950–5369 inclusive | 14s | Legacy / Closing

**Narrative beat:** Final view.

**Standalone AI-generation prompt:** Create an original, exceptionally detailed, photorealistic 1080×1920 vertical cinematic image and coherent motion-ready sequence of **Blue-hour Cour Napoléon, balanced historic façades and luminous glass pyramid; clear negative space for localized end title, no baked-in lettering**. Ground architecture in research-verified Louvre site geometry and appropriate historical era. Materials must read as actual French limestone, timber, iron, glass and weathered masonry where relevant; physically credible scale, gravity, construction logic and sunlight. Do not create fictitious façade reliefs or museum labels. Keep important architecture centered within vertical framing, reserve lower subtitle-safe space and upper title-safe space. Include visually motivated foreground, middle distance and background, nuanced color grading, believable Paris atmosphere and stable geometric perspective.

**Camera / lighting:** 24mm locked slow pullback; choose motivated, physically possible light and matching adjacent-shot time of day; use filmic natural contrast, restrained highlights, high-fidelity textures, stable architectural lines, and subtle motion rather than excessive drone movement. **Audio cue:** Original resolved chord and silence at end. **Editorial transition:** Match perspective, material or movement to adjacent shot; no extra numbered cuts. **Narration alignment:** use line 26 from each localized script, allow musical breathing room if line ends early.

**Negative prompt and QA:** No source photographs or stock, no documentary clips, no copyrighted artwork copies, no invented Louvre structures, no impossible city geography, no AI gibberish text, no extra glass pyramids, no hallucinated historical costumes, no anachronistic objects, no morphing stone geometry, no watermarks. For any pre-modern depiction add locale-specific “AI historical reconstruction” overlay in post, not baked into image. Compare approved still to site map and period reference guide. Save `shot_26_hero`, `shot_26_alt_a`, `shot_26_alt_b`, `shot_26_clean`, `shot_26_motion`, generation metadata, reviewer decision and provenance hash.

## 5. Six complete localized narration drafts — 26 lines each

These are complete editorial narration drafts aligned line-by-line to shots 01–26. **Record all lines in each language** with native-quality speakers or commercially authorized TTS voices; review pronunciation, inflection, idiom, breath and duration with a native editor. Short lines are deliberate: use the remaining shot time for music and visuals. If speech is too long, make a documented meaning-preserving local rewrite, not a faster unnatural delivery. Do not read section headings, shot numbers or reconstruction disclosure aloud unless editorially appropriate. Subtitles must follow the FINAL recorded script, not an unapproved draft. Use UTF-8, preserve accent marks and Cyrillic/CJK. Pronunciation guide: Louvre / Musée du Louvre, Seine, Cour Carrée, Cour Napoléon, Pierre Lescot, I. M. Pei.

### EN — full narration (26 beats)

01. Before the masterpieces, there was a fortress.

02. On the edge of medieval Paris, a king built defenses.

03. Its walls were meant to guard the city.

04. Beneath today’s museum, their traces remain.

05. This is the Louvre: centuries of history in one place.

06. A fortress slowly became a royal palace.

07. Renaissance stonework reshaped its face.

08. Every ruler left a different architectural layer.

09. Courtyards turned power into symmetry.

10. Grand galleries stretched toward the horizon.

11. The palace grew beside the Seine.

12. But its purpose was about to change.

13. Royal collections had once served the court.

14. In 1793, the Louvre opened as a public museum.

15. Art entered a new civic setting.

16. And the medieval foundations were never entirely lost.

17. Centuries later came another bold idea.

18. A pyramid of glass and metal.

19. Modern geometry confronted royal stone.

20. Below it, a new entrance helped connect the museum.

21. Watch the fortress become a palace, then a museum.

22. And the pyramid rises: another chapter begins.

23. Today, people gather where kings once ruled.

24. Old and new architecture reflect each other.

25. The Louvre survived by changing what it meant to the world.

26. From fortress to museum: a history still unfolding.


### ZH-CN — full narration (26 beats)

01. 在艺术珍品之前，这里曾是一座堡垒。

02. 中世纪的巴黎边缘，国王修建了防御工事。

03. 厚重城墙曾肩负守护城市的使命。

04. 今天的博物馆地下，仍能看见它的遗迹。

05. 这里就是卢浮宫，历史在此层层展开。

06. 堡垒逐渐变成了王室宫殿。

07. 文艺复兴的石雕重塑了它的面貌。

08. 不同的君主，留下不同的建筑印记。

09. 庭院与对称，展示着王权的秩序。

10. 宏伟长廊向远方延伸。

11. 宫殿沿着塞纳河不断扩展。

12. 但它的使命即将改变。

13. 王室收藏曾经主要服务于宫廷。

14. 一七九三年，卢浮宫作为公共博物馆开放。

15. 艺术进入了新的公共空间。

16. 而中世纪的地基并未完全消失。

17. 几个世纪后，一个大胆构想出现了。

18. 一座玻璃与金属构成的金字塔。

19. 现代几何与古老宫殿展开对话。

20. 金字塔下的新入口连接起博物馆空间。

21. 看，堡垒变成宫殿，又变成博物馆。

22. 玻璃金字塔升起，新的篇章开始了。

23. 如今，人们聚集在昔日王权的中心。

24. 新与旧，在玻璃倒影中相遇。

25. 卢浮宫不断改变，也不断获得新的意义。

26. 从堡垒到博物馆，这段历史仍在继续。


### DE-DE — full narration (26 beats)

01. Vor den Meisterwerken stand hier eine Festung.

02. Am Rand des mittelalterlichen Paris ließ ein König Befestigungen errichten.

03. Ihre Mauern sollten die Stadt schützen.

04. Unter dem heutigen Museum sind Spuren erhalten.

05. Das ist der Louvre: Geschichte in vielen Schichten.

06. Aus der Festung wurde allmählich ein Königspalast.

07. Die Renaissance gab den Fassaden ein neues Gesicht.

08. Jede Herrschaft hinterließ architektonische Spuren.

09. In den Höfen wurde Macht zu Symmetrie.

10. Prächtige Galerien öffneten lange Perspektiven.

11. Der Palast wuchs an der Seine.

12. Doch seine Aufgabe sollte sich ändern.

13. Die königlichen Sammlungen dienten einst dem Hof.

14. 1793 öffnete der Louvre als öffentliches Museum.

15. Kunst erhielt einen neuen öffentlichen Raum.

16. Die mittelalterlichen Fundamente blieben bestehen.

17. Jahrhunderte später kam eine kühne Idee.

18. Eine Pyramide aus Glas und Metall.

19. Moderne Geometrie begegnete königlichem Stein.

20. Darunter verband ein neuer Eingang die Museumsbereiche.

21. Seht, wie Festung, Palast und Museum ineinander übergehen.

22. Dann erhebt sich die Pyramide: ein neues Kapitel.

23. Heute treffen sich Menschen, wo einst Könige herrschten.

24. Alte und neue Architektur spiegeln sich.

25. Der Louvre blieb lebendig, weil sich seine Bedeutung wandelte.

26. Von der Festung zum Museum: eine Geschichte, die weitergeht.


### ES-419 — full narration (26 beats)

01. Antes de las obras maestras, aquí hubo una fortaleza.

02. En el París medieval, un rey levantó defensas.

03. Sus muros debían proteger la ciudad.

04. Bajo el museo actual todavía quedan vestigios.

05. Este es el Louvre: siglos de historia superpuestos.

06. La fortaleza se convirtió poco a poco en palacio real.

07. El Renacimiento transformó sus fachadas.

08. Cada reinado dejó nuevas huellas arquitectónicas.

09. Los patios expresaban poder mediante la simetría.

10. Grandes galerías abrían perspectivas interminables.

11. El palacio creció junto al Sena.

12. Pero su propósito estaba por cambiar.

13. Las colecciones reales servían antes a la corte.

14. En 1793, el Louvre abrió como museo público.

15. El arte encontró un nuevo espacio ciudadano.

16. Y los cimientos medievales nunca desaparecieron del todo.

17. Siglos después llegó una idea audaz.

18. Una pirámide de vidrio y metal.

19. La geometría moderna dialogó con la piedra antigua.

20. Debajo, una nueva entrada conectó el museo.

21. Mira cómo la fortaleza se vuelve palacio y museo.

22. Y surge la pirámide: comienza otro capítulo.

23. Hoy la gente se reúne donde antes gobernaban reyes.

24. Lo antiguo y lo nuevo se reflejan mutuamente.

25. El Louvre perduró al transformar su significado.

26. De fortaleza a museo: una historia que sigue viva.


### PT-BR — full narration (26 beats)

01. Antes das obras-primas, havia aqui uma fortaleza.

02. Na Paris medieval, um rei ergueu defesas.

03. Seus muros deveriam proteger a cidade.

04. Sob o museu atual, ainda restam vestígios.

05. Este é o Louvre: séculos de história sobrepostos.

06. A fortaleza virou, aos poucos, um palácio real.

07. O Renascimento transformou suas fachadas.

08. Cada reinado deixou marcas na arquitetura.

09. Os pátios expressavam poder por meio da simetria.

10. Grandes galerias criavam perspectivas impressionantes.

11. O palácio cresceu às margens do Sena.

12. Mas sua função estava prestes a mudar.

13. As coleções reais antes serviam à corte.

14. Em 1793, o Louvre abriu como museu público.

15. A arte ganhou um novo espaço para todos.

16. E as fundações medievais não desapareceram por completo.

17. Séculos depois, surgiu uma ideia ousada.

18. Uma pirâmide de vidro e metal.

19. A geometria moderna encontrou a pedra antiga.

20. Sob ela, uma nova entrada integrou o museu.

21. Veja a fortaleza virar palácio e depois museu.

22. Então surge a pirâmide: começa outro capítulo.

23. Hoje, pessoas se encontram onde reis governavam.

24. O antigo e o novo se refletem.

25. O Louvre permaneceu vivo ao transformar seu significado.

26. De fortaleza a museu: uma história em movimento.


### RU-RU — full narration (26 beats)

01. До шедевров здесь стояла крепость.

02. На окраине средневекового Парижа король возвёл укрепления.

03. Их стены должны были защищать город.

04. Под нынешним музеем сохранились их следы.

05. Это Лувр: века истории, слой за слоем.

06. Постепенно крепость превратилась в королевский дворец.

07. Ренессанс преобразил его фасады.

08. Каждый правитель оставлял свой архитектурный след.

09. Дворы превращали власть в строгую симметрию.

10. Величественные галереи уходили вдаль.

11. Дворец рос вдоль Сены.

12. Но его назначение вскоре изменилось.

13. Королевские собрания прежде служили двору.

14. В 1793 году Лувр открылся как публичный музей.

15. Искусство обрело новое общественное пространство.

16. А средневековые основания не исчезли бесследно.

17. Спустя столетия возникла смелая идея.

18. Пирамида из стекла и металла.

19. Современная геометрия встретилась с древним камнем.

20. Под ней новый вход связал музейные пространства.

21. Крепость становится дворцом, а затем музеем.

22. И возникает пирамида: начинается новая глава.

23. Сегодня люди собираются там, где правили короли.

24. Старое и новое отражаются друг в друге.

25. Лувр сохранился, меняя своё значение для мира.

26. От крепости к музею: история продолжается.


## 6. Localization, subtitles and on-screen typography

Create six separate script finalizations, narration WAVs, time-aligned SRT and ASS subtitle tracks, burned-in subtitle deliverables and optional clean masters. Subtitle events align to spoken words, not merely full shot durations; use no more than two lines at a time, readable high-contrast sans-serif with subtle shadow and generous mobile safe margins. Prefer Noto Sans / equivalent for Latin, Noto Sans CJK SC for Chinese, Noto Sans for Cyrillic; verify licensing and glyph coverage. Chinese Simplified only for ZH-CN; neutral Latin American Spanish for ES-419; Brazilian idiom for PT-BR; German and Russian native editorial review. Avoid untranslatable text baked into AI images. Use consistent visual system but locally adjust line breaks and font size, never shrink below readability.

Suggested localized opening cards: EN **THE LOUVRE / From Fortress to Museum**; ZH-CN **卢浮宫 / 从堡垒到艺术殿堂**; DE-DE **DER LOUVRE / Von der Festung zum Museum**; ES-419 **EL LOUVRE / De fortaleza a museo**; PT-BR **O LOUVRE / De fortaleza a museu**; RU-RU **ЛУВР / От крепости к музею**. Closing title and AI historical reconstruction disclosures must also be localized. Provide exact final overlay text in a locale manifest. Render an end slate that remains legible within shot 26 without adding time.

## 7. Original score, sound design and licensing

Compose a genuinely original orchestral score or use properly licensed material explicitly cleared for commercial online video and six localized derivatives. No imitation of a living composer or recognizable copyrighted theme. Suggested six-act arrangement: 00:00–00:18 mysterious low strings and stone ambience; 00:18–00:25 full reveal bloom; 00:25–01:10 courtly textures and steady harmonic movement (do not falsely present reconstructed period music as authentic); 01:10–01:40 human-scale intimate theme; 01:40–02:04 geometric rhythmic tension; 02:04–02:16 orchestral apex; 02:16–02:59 spacious reflective resolution. Produce original/licensed footfalls, stone-room ambience, river air, gallery reverberation and gentle courtyard sound, mixed under voice. Avoid using museum ambient recordings or copyrighted public performances without rights. Keep VO clear and dynamic range mobile-friendly. Record music composer, stems, license, dates, rights holder and cue sheets.

## 8. Six complete localized publishing packages

For each locale output `youtube/{locale}/title.txt`, `description.md`, `tags.txt`, `hashtags.txt`, `pinned_comment.txt`, and 3 alternative original AI-generated thumbnail candidates plus chosen thumbnail. The following is a full starting package; fact-check and polish for search intent and natural native language. Append verified primary-source links, AI reconstruction disclosure, music credits when required and a non-misleading CTA in final descriptions.

### EN — YouTube publishing copy

**Title:** Louvre Museum: From Medieval Fortress to World-Famous Museum

**Description draft:** Discover how the Louvre evolved from a medieval fortress into a royal palace, a public museum, and a modern architectural icon. Explore its Renaissance façades, grand galleries, and I. M. Pei’s glass pyramid. Historical scenes are AI reconstructions. Add verified official research links and music credit if required. Encourage viewers to subscribe for the next architectural episode.

**Tags:** Louvre Museum,Paris architecture,Louvre pyramid,history of Louvre,I M Pei,medieval Paris,French Renaissance,architecture documentary,YouTube Shorts

**Hashtags:** #Louvre #Paris #Architecture #History #Shorts

**Pinned comment:** Which transformation of the Louvre surprised you most: fortress, palace, museum, or glass pyramid?

**Thumbnail overlay:** Louvre Museum — create a SHORTER native-language high-impact 2–5-word variant, check at phone size.


### ZH-CN — YouTube publishing copy

**Title:** 卢浮宫：从中世纪堡垒到世界艺术殿堂

**Description draft:** 走进巴黎卢浮宫，探索它从中世纪堡垒、王室宫殿到公共博物馆的历史变迁，以及贝聿铭玻璃金字塔背后的建筑故事。历史场景为 AI 重建。 Add verified official research links and music credit if required. Encourage viewers to subscribe for the next architectural episode.

**Tags:** 卢浮宫,巴黎,玻璃金字塔,贝聿铭,法国历史,建筑纪录片,文艺复兴,世界博物馆,短视频

**Hashtags:** #卢浮宫 #巴黎 #建筑 #历史 #纪录片

**Pinned comment:** 卢浮宫的哪一次转变最令你惊讶：堡垒、宫殿、博物馆，还是玻璃金字塔？

**Thumbnail overlay:** 卢浮宫：从中世纪堡垒到世界艺术殿堂 — create a SHORTER native-language high-impact 2–5-word variant, check at phone size.


### DE-DE — YouTube publishing copy

**Title:** Der Louvre: Von der mittelalterlichen Festung zum Weltmuseum

**Description draft:** Entdecke, wie aus einer mittelalterlichen Festung ein Königspalast, ein öffentliches Museum und ein architektonisches Wahrzeichen wurde. Mit Renaissancefassaden und der Glaspyramide von I. M. Pei. Historische Szenen sind KI-Rekonstruktionen. Add verified official research links and music credit if required. Encourage viewers to subscribe for the next architectural episode.

**Tags:** Louvre,Paris,Architektur,Louvre Pyramide,Geschichte des Louvre,I M Pei,Renaissance,Museum,Dokumentation

**Hashtags:** #Louvre #Paris #Architektur #Geschichte #Shorts

**Pinned comment:** Welche Verwandlung des Louvre fasziniert dich am meisten?

**Thumbnail overlay:** Der Louvre — create a SHORTER native-language high-impact 2–5-word variant, check at phone size.


### ES-419 — YouTube publishing copy

**Title:** Museo del Louvre: De fortaleza medieval a ícono mundial

**Description draft:** Descubre cómo el Louvre pasó de fortaleza medieval a palacio real, museo público e ícono arquitectónico. Recorremos sus fachadas renacentistas y la pirámide de vidrio de I. M. Pei. Las escenas históricas son reconstrucciones con IA. Add verified official research links and music credit if required. Encourage viewers to subscribe for the next architectural episode.

**Tags:** Louvre,París,arquitectura,pirámide del Louvre,historia del Louvre,I M Pei,Renacimiento,museos,documental corto

**Hashtags:** #Louvre #París #Arquitectura #Historia #Shorts

**Pinned comment:** ¿Qué etapa del Louvre te impresiona más: fortaleza, palacio, museo o pirámide?

**Thumbnail overlay:** Museo del Louvre — create a SHORTER native-language high-impact 2–5-word variant, check at phone size.


### PT-BR — YouTube publishing copy

**Title:** Museu do Louvre: De fortaleza medieval a ícone mundial

**Description draft:** Conheça a transformação do Louvre: de fortaleza medieval a palácio real, museu público e marco da arquitetura. Veja as fachadas renascentistas e a pirâmide de vidro de I. M. Pei. Cenas históricas são reconstruções com IA. Add verified official research links and music credit if required. Encourage viewers to subscribe for the next architectural episode.

**Tags:** Louvre,Paris,arquitetura,pirâmide do Louvre,história do Louvre,I M Pei,Renascimento,museu,documentário curto

**Hashtags:** #Louvre #Paris #Arquitetura #História #Shorts

**Pinned comment:** Qual transformação do Louvre mais surpreende você?

**Thumbnail overlay:** Museu do Louvre — create a SHORTER native-language high-impact 2–5-word variant, check at phone size.


### RU-RU — YouTube publishing copy

**Title:** Лувр: От средневековой крепости до музея мирового значения

**Description draft:** Узнайте, как Лувр превратился из средневековой крепости в королевский дворец, публичный музей и архитектурный символ Парижа. От фасадов Ренессанса до стеклянной пирамиды Бэй Юймина. Исторические сцены реконструированы с помощью ИИ. Add verified official research links and music credit if required. Encourage viewers to subscribe for the next architectural episode.

**Tags:** Лувр,Париж,архитектура,пирамида Лувра,история Лувра,Бэй Юймин,Ренессанс,музей,документальный фильм

**Hashtags:** #Лувр #Париж #Архитектура #История #Shorts

**Pinned comment:** Какое превращение Лувра удивило вас больше всего?

**Thumbnail overlay:** Лувр — create a SHORTER native-language high-impact 2–5-word variant, check at phone size.


## 9. Six individually localized thumbnail-generation prompts

Produce 3 wholly original AI image candidates **per locale** (18 total), each 1080×1920 source, with an additional 1280×720 optional cross-platform crop; all typography must be applied later in the compositor and proofread. Use consistent visual identity but choose local headline length for readability. Candidate A: majestic Cour Napoléon, glass pyramid sharply silhouetted against golden palace façade, deep twilight blue, clean upper-third space, high-detail photorealistic AI scene. Candidate B: split-era conceptual transition, left researched medieval Louvre fortress reconstruction, right modern pyramid and palace; visible editorial division, explicit AI reconstruction disclosure, no fake archival photograph. Candidate C: low-angle geometric pyramid grid reflecting accurately arranged Renaissance façades, dramatic but plausible lighting, high subject contrast. Generate all 18 from original prompts/seeds, no source-photo editing or copying. Native reviewer signs off each localized title, thumbnail and mobile-size crop. Avoid fake Mona Lisa reproduction and misleading claims such as “the secret they hid.”

## 10. Deliverable directory and production implementation

```text
Episode_61_Louvre_Museum/
  research/{verified_sources.md,fact_register.csv,site_geometry_map.md,period_reference_guide.md,reconstruction_disclosures.md}
  scripts/{EN,ZH-CN,DE-DE,ES-419,PT-BR,RU-RU}/{narration_draft.md,narration_final.md,pronunciation.md,editor_signoff.md}
  assets/shot_01...shot_26/{hero,alt_a,alt_b,clean,motion,prompt.json,provenance.json,qa.png}
  audio/{locale}/{narration.wav,mix.wav,stems/}
  music/{score.wav,stems/,cue_sheet.csv,licenses/}
  subtitles/{locale}/{final.srt,final.ass}
  graphics/{locale}/{opening.png,closing.png,reconstruction_label.png}
  thumbnails/{locale}/{candidate_a.png,candidate_b.png,candidate_c.png,selected.png}
  youtube/{locale}/{title.txt,description.md,tags.txt,hashtags.txt,pinned_comment.txt}
  masters/{locale}/Episode_61_Louvre_{locale}_179s_1080x1920_30fps.mp4
  qa/{locale}/{ffprobe.json,decoded_frames.txt,subtitle_report.md,audio_report.md,visual_review.md,acceptance.json}
  provenance/{asset_manifest.csv,licenses.md,tool_terms_snapshots/,sha256sums.txt}
  build/{render.py,validate.py,requirements.txt,runbook.md}
  delivery/README.md
```

Use deterministic edit manifests keyed by frame numbers. Create render pipeline with FFmpeg or equivalent, with explicit `fps=30`, 1080×1920 scale/crop strategy and fixed 5,370-frame timeline. Normalize all source sequences to CFR; don't rely on nominal source fps. Use subtitle safe-area checks, validate glyph rendering for six scripts, test short samples before full render, and store reusable editable timelines. Preserve all raw AI prompts and generated masters for provenance. Include machine-readable shot CSV with columns shot, part, start_frame, end_frame, duration_frames, reveal_marker, reconstruction_flag, visual_asset, VO_line_id, audio_cue.

## 11. Automated QA and acceptance gates

**Hard fail unless all pass:**

1. Exactly 6 unique MP4s, one per locale; each 1080×1920, 9:16, progressive, constant 30fps, 5,370 decoded video frames and 179.000s frame-derived runtime; no black/empty accidental segments or frozen/malformed frames.
2. Exactly 26 numbered shots per film; cut boundaries match shot grid to frame; reveal shot 05 is frames 540–749 and climax shots 21–22 frames 3720–4079. Visual continuity and meaningful two peaks confirmed by human review.
3. 26 individually generated original visual sequences with complete prompt/seed/provider/license/hash records; no stock/webcam/photographic/documentary/archival sources in the picture timeline. All historical reconstructions labeled appropriately in all languages.
4. Historical fact register completed; claims verified from authoritative sources; architectural geometry approved; no unverified figures, false UNESCO claims, impossible historic reconstructions or fabricated museum exhibits.
5. Native-quality final narration for every locale, 26 mapped lines or approved documented adaptations; no clipped words, incorrect pronunciation or unnatural speed; exact subtitle synchronization and no font tofu/missing diacritics.
6. Audio rights validated for commercial worldwide YouTube publication, all required licenses stored; intelligible voice, no clipping, correct loudness/peak and clean final audio tail.
7. All six locale packages contain title, description, tags, hashtags, pinned comment, opening/closing graphics and three original thumbnail candidates; factual, culturally appropriate, spellchecked and no misleading clickbait.
8. Verify title/subtitle legibility at mobile dimensions and within platform-safe areas; inspect all 26 shots for geometric drift, incorrect reflections, anachronisms and visible AI artifacts.
9. Output `qa/release_summary.md` with PASS/FAIL for every gate, exact evidence paths, reviewer, date, exceptions and remediation. **Do not declare PASS if any evidence is missing.**

## 12. Execution order and failure protocol

Phase A: research and claim register; Phase B: finalize shot visual reference maps; Phase C: generate original AI visual assets with alternates and provenance; Phase D: produce six native narration recordings and edit-specific translations; Phase E: compose/license music and design sound; Phase F: create subtitles, localized overlays and metadata; Phase G: render six independent masters; Phase H: machine QA and human historical/visual/native-language review; Phase I: final delivery report with actual file paths, SHA-256 checksums, remaining caveats and licenses. If a generation, license, source verification or QA gate fails, **stop that deliverable, log failure and correct it**; do not fabricate output or report success. If AI visual tools or internet research are unavailable, supply a precise blocker report and continue only with legitimately completable stages.

**Final instruction to Codex:** Produce the episode as an executable end-to-end production with original, traceable assets and verified facts, not a generic storyboard. Preserve the immutable six-language 179-second 26-shot contract and both cinematic moments. Return a delivery manifest and honest evidence-based acceptance report.
