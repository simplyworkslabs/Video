
- **EN** — Why Don't Starlink Satellites Fall Back to Earth? 🛰️
- **DE** — Warum fallen Starlink-Satelliten nicht auf die Erde? 🛰️ *live*
- **RU** — Почему спутники Starlink не падают на Землю? 🛰️ *live*

---

Attached is the Codex prompt you created to generate the English and Chinese (EN/ZH) videos. Codex has finished creating the videos in this folder:

`C:\Projects\Video\output\starlink_orbit`

Please create an additional prompt that adds German and Russian, so we can generate two more videos in those languages.

---
---

I recommend treating this as a **multilingual extension of the existing Starlink video project**, rather than creating two new projects from scratch.

The additional Codex prompt below instructs Codex to reuse the completed English and Chinese (EN/ZH) videos' source code, animations, visual assets, scientific calculations, background music, and rendering pipeline, while adding German (DE) and Russian (RU) language support.

It preserves the original eight-scene storyboard, cinematic night-sky theme, scientific accuracy requirements, and video specifications from your attached prompt.&#x20;

003_StarLink.md



The main changes will be:

- Native German and Russian voiceovers.
- Fully localized subtitles and on-screen text.
- Metric units for both languages.
- Language-specific narration timing and animation synchronization.
- Localized thumbnails and YouTube metadata.
- Reusable multilingual architecture for adding more languages in the future.
- Protection of the completed English and Chinese videos.

You can give the following prompt directly to Codex.

# Codex Prompt: Extend the Starlink Orbit Video Project — German (DE) and Russian (RU)

## 1. Project Overview

The English (EN) and Chinese (ZH) versions of the educational YouTube Short **"Why Do Starlink Satellites Stay in Orbit?"** have already been successfully implemented and rendered.

The existing output folder is:

`C:\Projects\Video\output\starlink_orbit`

Extend the existing project to generate two additional, professionally localized versions:

| Language | Language code | Locale | Video title                                            |
| -------- | ------------- | ------ | ------------------------------------------------------ |
| German   | DE            | de-DE  | Warum bleiben Starlink-Satelliten in ihrer Umlaufbahn? |
| Russian  | RU            | ru-RU  | Почему спутники Starlink остаются на орбите?           |

This is an extension of the existing project, not a new video project.

The final result should be four independently rendered language versions:

- English (EN) — existing
- Chinese (ZH) — existing
- German (DE) — new
- Russian (RU) — new

Both new videos must maintain the same scientific accuracy, visual identity, animation quality, and production standards as the existing English and Chinese versions.

---

## 2. Inspect and Reuse the Existing Implementation

Before making changes, thoroughly inspect the existing video-generation project and completed output files.

Identify:

- Existing project architecture.
- Video rendering pipeline.
- Language configuration and localization system.
- English and Chinese narration scripts.
- Scene configurations.
- Animation components.
- Scientific calculation modules.
- Text-to-speech implementation.
- Available TTS voices and language support.
- Subtitle generation and synchronization.
- Font configuration.
- Background music and sound effects.
- Thumbnail generation.
- YouTube metadata generation.
- Output directory structure.
- Existing rendering commands and dependencies.

Reuse the successful implementation wherever practical.

The completed English version should serve as the primary semantic and scientific reference. The Chinese implementation should also be examined to understand how multilingual support has already been implemented.

### Preserve existing assets

Reuse:

- Earth rendering and textures.
- Starlink satellite models and illustrations.
- Orbital trajectories.
- Gravity and velocity vectors.
- Newton's cannonball demonstration.
- Atmospheric drag animations.
- Thruster adjustment animations.
- Atmospheric reentry animations.
- Cinematic night-sky backgrounds.
- Gradient color palette.
- Camera movements.
- Scene transitions.
- Background music.
- Licensed sound effects.
- Scientific equations and calculations.
- Existing branding and channel identity.

Do not unnecessarily regenerate assets that are independent of language.

However, any visual assets containing embedded English or Chinese text must be properly localized for each new language.

### Backward compatibility

- Do not overwrite the existing EN/ZH videos or deliverables.
- Do not introduce regressions into existing rendering workflows.
- Do not automatically rerender the English and Chinese videos.
- Preserve existing language configuration and command-line behavior.
- Avoid duplicating entire rendering implementations for each language.
- Extend the existing localization architecture instead of creating separate, unrelated projects.

---

## 3. Technical Specifications

Both new videos must use the following specifications:

| Property             | Requirement                                   |
| -------------------- | --------------------------------------------- |
| Platform             | YouTube Shorts                                |
| Orientation          | Vertical, 9:16                                |
| Resolution           | 1080 × 1920                                   |
| Preferred frame rate | 30 fps                                        |
| Target duration      | 75–90 seconds                                 |
| Maximum duration     | 120 seconds                                   |
| Video format         | MP4                                           |
| Video codec          | H.264                                         |
| Audio codec          | AAC                                           |
| Narration            | Native-quality German or Russian              |
| Subtitles            | Fully localized and synchronized              |
| Audience             | General public, students, science enthusiasts |
| Visual style         | Same cinematic night-sky theme as EN/ZH       |

Use the existing production settings for video quality, encoding, audio normalization, and transitions wherever appropriate.

German and Russian videos do not need to have identical durations.

Natural narration and accurate synchronization are more important than forcing every language into exactly the same timeline.

---

## 4. Multilingual Architecture

Extend the existing language configuration to support:

| Code | Locale                   | Language name |
| ---- | ------------------------ | ------------- |
| en   | en-US                    | English       |
| zh   | Preserve existing locale | Chinese       |
| de   | de-DE                    | Deutsch       |
| ru   | ru-RU                    | Русский       |

Adapt to the project's existing conventions rather than unnecessarily restructuring working code.

Each language configuration should support:

- Language code and locale.
- Localized video title.
- Narration script for each scene.
- On-screen headings and labels.
- Subtitle text.
- TTS provider and voice identifier.
- Voice speaking rate.
- Font family and fallback fonts.
- Number formatting.
- Measurement unit formatting.
- Scene duration.
- Thumbnail text.
- YouTube title and description.
- Hashtags.
- Pinned comment.
- Output filenames.

Keep shared scientific data, animations, rendering components, and visual themes language-independent.

Avoid hardcoding English text inside animation components.

Move remaining hardcoded strings into localization resources when necessary.

A conceptual localization structure could look like:

```
locales/
    en.json
    zh.json
    de.json
    ru.json
```

Use the existing project structure if it already provides an equivalent mechanism.

All localization files must use UTF-8 encoding.

---

## 5. Localization Principles

The German and Russian versions must feel like professionally produced native-language educational videos, not literal machine translations.

### German

Use:

- Natural Standard German (Hochdeutsch).
- Clear, conversational sentences.
- Appropriate German scientific terminology.
- Friendly, engaging educational language.
- Metric measurements.
- German decimal separators.

Avoid:

- Excessively long compound sentences.
- Overly academic terminology.
- Awkward literal translations from English.
- Unnecessary English words.

### Russian

Use:

- Natural Standard Russian.
- Clear, conversational sentences.
- Appropriate Russian scientific terminology.
- Accessible explanations suitable for a general audience.
- Correct grammatical cases and word agreement.
- Metric measurements.
- Russian decimal separators.

Avoid:

- Unnatural English sentence structures.
- Excessively formal scientific language.
- Awkward transliteration.
- Incorrect word stress in narration.

Keep the Starlink brand name recognizable in both languages.

### Scientific terminology

| English             | German                           | Russian                   |
| ------------------- | -------------------------------- | ------------------------- |
| Gravity             | Schwerkraft                      | Гравитация                |
| Orbit               | Umlaufbahn                       | Орбита                    |
| Orbital speed       | Umlaufgeschwindigkeit            | Орбитальная скорость      |
| Sideways velocity   | Seitwärtsgeschwindigkeit         | Скорость движения вбок    |
| Low Earth orbit     | Niedrige Erdumlaufbahn           | Низкая околоземная орбита |
| Atmospheric drag    | Atmosphärischer Widerstand       | Атмосферное сопротивление |
| Orbital correction  | Bahnkorrektur                    | Коррекция орбиты          |
| Thrusters           | Triebwerke                       | Двигатели                 |
| Orbital decay       | Absinken der Umlaufbahn          | Снижение орбиты           |
| Atmospheric reentry | Wiedereintritt in die Atmosphäre | Вход в атмосферу          |
| Earth's curvature   | Erdkrümmung                      | Кривизна Земли            |
| Free fall           | Freier Fall                      | Свободное падение         |

Use these terms naturally within the narration.

---

## 6. German and Russian Scene-by-Scene Narration

Preserve the existing eight-scene storyboard and scientific progression.

Use the following scripts as the starting point.

Minor linguistic refinements are permitted to improve natural pronunciation, clarity, and synchronization, provided the scientific meaning remains unchanged.

### Scene 1 — The Hook

Original reference timing: 0–9 seconds.

**German narration:**

„Tausende Starlink-Satelliten umkreisen die Erde. Aber warum fallen sie nicht einfach herunter? Was hält sie eigentlich dort oben?“

**Russian narration:**

«Тысячи спутников Starlink вращаются вокруг Земли. Но почему они не падают? Что удерживает их на орбите?»

**German on-screen title:**

WARUM FALLEN STARLINK-SATELLITEN NICHT HERUNTER?

**Russian on-screen title:**

ПОЧЕМУ СПУТНИКИ STARLINK НЕ ПАДАЮТ?

Reuse the existing opening Earth and satellite animation.

---

### Scene 2 — Gravity Still Works in Space

Original reference timing: 9–21 seconds.

**German narration:**

„Das Überraschende ist: Sie fallen tatsächlich! Die Schwerkraft zieht sie ständig zur Erde hin. Denn auch im Weltraum wirkt die Schwerkraft.“

**Russian narration:**

«Самое удивительное — они действительно падают! Земное притяжение постоянно тянет их к планете. Ведь гравитация действует и в космосе.»

**German on-screen text:**

- SCHWERKRAFT DER ERDE
- AUCH IM WELTRAUM WIRKT SCHWERKRAFT!

**Russian on-screen text:**

- ЗЕМНОЕ ПРИТЯЖЕНИЕ
- В КОСМОСЕ ТОЖЕ ЕСТЬ ГРАВИТАЦИЯ!

Preserve the existing gravity animation.

The gravity arrow must always point toward Earth's center.

---

### Scene 3 — The Secret Is Sideways Speed

Original reference timing: 21–36 seconds.

**German narration:**

„Doch Starlink-Satelliten bewegen sich auch unglaublich schnell seitwärts — mit rund siebenundzwanzigtausenddreihundert Kilometern pro Stunde in einer typischen niedrigen Umlaufbahn. Während sie fallen, bewegen sie sich so schnell vorwärts, dass sich die Erdoberfläche unter ihnen wegkrümmt.“

**Russian narration:**

«Но спутники Starlink движутся ещё и с огромной скоростью — около двадцати семи тысяч трёхсот километров в час на типичной низкой орбите. Пока спутник падает, он движется вперёд настолько быстро, что поверхность Земли изгибается под ним.»

**German on-screen text:**

- SCHWERKRAFT + SEITWÄRTSBEWEGUNG = UMLAUFBAHN
- CA. 27.300 KM/H

**Russian on-screen text:**

- ГРАВИТАЦИЯ + ДВИЖЕНИЕ ВБОК = ОРБИТА
- ОКОЛО 27 300 КМ/Ч

Replace the English miles-per-hour measurement with kilometers per hour.

Preserve the scientific distinction between gravity as a force and velocity as motion.

Do not present velocity as an outward force.

---

### Scene 4 — Always Falling, but Missing Earth

Original reference timing: 36–49 seconds.

**German narration:**

„Stell dir vor, du wirfst einen Ball. Je schneller du ihn wirfst, desto weiter fliegt er. Ist er schnell genug, krümmt sich die Erdoberfläche unter ihm weg. Genau das ist die Grundidee einer Umlaufbahn!“

**Russian narration:**

«Представьте, что вы бросаете мяч. Чем быстрее вы его бросите, тем дальше он полетит. При достаточной скорости поверхность Земли будет изгибаться под ним. В этом и заключается основной принцип орбиты!»

**German on-screen text:**

- IDEALISIERTES BEISPIEL
- IMMER IM FREIEN FALL

**Russian on-screen text:**

- ИДЕАЛИЗИРОВАННЫЙ ПРИМЕР
- ПОСТОЯННОЕ СВОБОДНОЕ ПАДЕНИЕ

Reuse the existing Newton's cannonball demonstration.

The illustration must remain an idealized example without atmospheric drag.

Do not suggest that an ordinary cannon could launch a real satellite into orbit.

---

### Scene 5 — How Fast Is a Starlink Satellite?

Original reference timing: 49–60 seconds.

**German narration:**

„In etwa fünfhundertfünfzig Kilometern Höhe bewegt sich ein Satellit mit rund sieben Komma sechs Kilometern pro Sekunde. Damit umrundet er die Erde in ungefähr fünfundneunzig Minuten!“

**Russian narration:**

«На высоте около пятисот пятидесяти километров спутник движется со скоростью примерно семь целых шесть десятых километра в секунду. Один оборот вокруг Земли занимает всего около девяноста пяти минут!»

**German on-screen text:**

- HÖHE: ≈ 550 KM
- GESCHWINDIGKEIT: ≈ 7,6 KM/S
- UMLAUFZEIT: ≈ 95 MINUTEN

**Russian on-screen text:**

- ВЫСОТА: ≈ 550 КМ
- СКОРОСТЬ: ≈ 7,6 КМ/С
- ОДИН ОБОРОТ: ≈ 95 МИНУТ

Additional example labels:

- DE: BEISPIEL EINER KREISFÖRMIGEN UMLAUFBAHN
- RU: ПРИМЕР КРУГОВОЙ ОРБИТЫ

Reuse the existing time-compressed orbital animation and scientific calculation module.

Clearly communicate that 550 km represents an example orbital altitude, not the altitude of every Starlink satellite.

---

### Scene 6 — Do Satellites Need Engines?

Original reference timing: 60–74 seconds.

**German narration:**

„Brauchen Starlink-Satelliten also ständig ihre Triebwerke? Nein. Ihre Bewegung hält sie auf der Umlaufbahn. Doch selbst die dünne obere Atmosphäre bremst sie etwas ab. Deshalb korrigieren ihre Triebwerke gelegentlich die Umlaufbahn.“

**Russian narration:**

«Значит, спутникам Starlink нужно постоянно включать двигатели? Нет. Орбитальное движение удерживает их на орбите. Но даже разреженная верхняя атмосфера немного тормозит спутники. Поэтому двигатели периодически корректируют их орбиту.»

**German on-screen text:**

- ATMOSPHÄRISCHER WIDERSTAND
- KLEINE BAHNKORREKTUREN
- KEIN DAUERHAFTER SCHUB NÖTIG

**Russian on-screen text:**

- АТМОСФЕРНОЕ СОПРОТИВЛЕНИЕ
- НЕБОЛЬШИЕ КОРРЕКЦИИ ОРБИТЫ
- ПОСТОЯННАЯ ТЯГА НЕ НУЖНА

Preserve the existing atmospheric drag and thruster animations.

Do not introduce continuous engine flames or unrealistic propulsion effects.

---

### Scene 7 — What Happens When a Satellite Stops Working?

Original reference timing: 74–84 seconds.

**German narration:**

„Kann ein Satellit seine Umlaufbahn nicht mehr halten, lässt ihn der atmosphärische Widerstand allmählich absinken. Schließlich tritt er wieder in die Atmosphäre ein und erhitzt sich dabei stark.“

**Russian narration:**

«Если спутник больше не может поддерживать свою орбиту, атмосферное сопротивление постепенно снижает её. В конце концов спутник входит в плотные слои атмосферы и сильно нагревается.»

**German on-screen text:**

LUFTWIDERSTAND → NIEDRIGERE UMLAUFBAHN → WIEDEREINTRITT

**Russian on-screen text:**

СОПРОТИВЛЕНИЕ → СНИЖЕНИЕ ОРБИТЫ → ВХОД В АТМОСФЕРУ

Preserve the existing orbital decay and reentry animations.

Do not imply that every failed satellite immediately falls to Earth.

---

### Scene 8 — Memorable Conclusion

Original reference timing: 84–90 seconds.

**German narration:**

„Das Geheimnis ist also nicht, der Schwerkraft zu entkommen. Satelliten bewegen sich seitwärts so schnell, dass sie ständig um die Erde herumfallen. Das ist eine Umlaufbahn!“

**Russian narration:**

«Секрет не в том, чтобы избежать гравитации. Спутники движутся вперёд так быстро, что постоянно падают вокруг Земли. Это и есть орбита!»

**German closing text:**

SATELLITEN ENTKOMMEN NICHT DER SCHWERKRAFT.

SIE FALLEN UM DIE ERDE HERUM!

**Russian closing text:**

СПУТНИКИ НЕ ИЗБЕГАЮТ ГРАВИТАЦИИ.

ОНИ ПАДАЮТ ВОКРУГ ЗЕМЛИ!

**German closing slogan:**

Bleib neugierig. Lerne weiter.

**Russian closing slogan:**

Не теряйте любознательности. Продолжайте учиться.

**Localized Subscribe / Follow animation:**

- DE: ABONNIEREN
- RU: ПОДПИСАТЬСЯ

Reuse the existing closing animation and branding.

---

## 7. Scientific Accuracy and Regional Number Formatting

Reuse the existing verified scientific data and calculation module.

The scientific principles must remain consistent across all four languages.

Preserve:

- Earth's mean radius: approximately 6,371 km.
- Earth's gravitational parameter: approximately 398,600 km³/s².
- Example orbital altitude: 550 km.
- Orbital speed: approximately 7.6 km/s.
- Orbital speed: approximately 27,300 km/h.
- Orbital period: approximately 95 minutes.

Use locale-specific number formatting:

| Value          | English     | German      | Russian     |
| -------------- | ----------- | ----------- | ----------- |
| Altitude       | 550 km      | 550 km      | 550 км      |
| Orbital speed  | 7.6 km/s    | 7,6 km/s    | 7,6 км/с    |
| Speed per hour | 27,300 km/h | 27.300 km/h | 27 300 км/ч |
| Orbital period | 95 minutes  | 95 Minuten  | 95 минут    |
| Earth's radius | 6,371 km    | 6.371 km    | 6 371 км    |

Do not introduce imperial measurements into the German or Russian versions.

Where the existing animation uses scientific formulas, preserve the mathematical notation while localizing explanatory text.

Translate any applicable scientific disclaimers:

| English           | German                 | Russian                 |
| ----------------- | ---------------------- | ----------------------- |
| Not to scale      | Nicht maßstabsgetreu   | Не в масштабе           |
| Idealized example | Idealisiertes Beispiel | Идеализированный пример |
| Time accelerated  | Zeitraffer             | Ускоренное время        |
| Example orbit     | Beispielumlaufbahn     | Пример орбиты           |
| Earth's center    | Erdmittelpunkt         | Центр Земли             |
| Gravity           | Schwerkraft            | Гравитация              |
| Velocity          | Geschwindigkeit        | Скорость                |

Ensure that all gravity vectors, velocity vectors, trajectories, and scientific demonstrations retain their original physical accuracy.

---

## 8. Native-Language Voiceover Requirements

Use the existing TTS provider if it supports high-quality German and Russian voices.

Inspect the available voices before selecting them.

### German voice

- Locale: de-DE
- Accent: Native Standard German.
- Style: Professional educational narrator.
- Tone: Friendly, curious, knowledgeable, and slightly energetic.
- Delivery: Clear and conversational.
- Pacing: Moderate and natural.

### Russian voice

- Locale: ru-RU
- Accent: Native Standard Russian.
- Style: Professional educational narrator.
- Tone: Friendly, curious, knowledgeable, and slightly energetic.
- Delivery: Clear and conversational.
- Pacing: Moderate and natural.

Prefer neural or equivalent high-quality voices.

Maintain a similar narration personality to the existing English and Chinese versions.

Do not randomly switch voices between scenes.

### Pronunciation requirements

Ensure natural pronunciation of:

**German:**

- Starlink
- Schwerkraft
- Umlaufbahn
- Seitwärtsgeschwindigkeit
- Atmosphärischer Widerstand
- Sieben Komma sechs
- Fünfhundertfünfzig Kilometer
- Fünfundneunzig Minuten

**Russian:**

- Starlink
- Гравитация
- Орбита
- Орбитальная скорость
- Атмосферное сопротивление
- Семь целых шесть десятых
- Пятьсот пятьдесят километров
- Девяносто пять минут

Use pronunciation overrides, phonetic hints, or SSML if supported and necessary.

Keep pronunciation-specific instructions separate from displayed subtitle text.

Never display phonetic spelling or TTS control markup in the video.

Generate and inspect short voice samples before rendering complete narration.

If the current provider does not support suitable German or Russian voices, select a compatible alternative without disrupting the existing EN/ZH implementation.

Do not hardcode unverified voice identifiers.

---

## 9. Language-Specific Scene Timing and Synchronization

This is a critical implementation requirement.

German and Russian sentences have different lengths and speech rhythms compared with English and Chinese.

Do not simply replace the existing narration audio while keeping all original scene durations fixed.

For each language:

1. Generate narration audio separately for each scene.
2. Measure the actual audio duration.
3. Obtain word-level or phrase-level timestamps when available.
4. Calculate language-specific scene durations.
5. Rebuild the scene timeline.
6. Synchronize visual animations with narration.
7. Synchronize subtitles with the actual spoken audio.
8. Adjust transitions and background music.
9. Render and validate the complete localized video.

Use the existing animation timing system where practical.

If necessary, introduce semantic animation cues, such as:

- Gravity explanation begins.
- Gravity arrow appears.
- Sideways velocity explanation begins.
- Velocity arrow appears.
- Orbital speed is announced.
- Orbital speed label appears.
- Cannonball example begins.
- Atmospheric drag is introduced.
- Thruster correction begins.
- Reentry explanation begins.
- Final scientific takeaway appears.

Animation events should be triggered by the appropriate narration phrase or scene-relative timestamp.

Important scientific graphics must appear when the narrator discusses them.

### Duration requirements

- Target duration: 75–90 seconds.
- Maximum duration: 120 seconds.
- Allow reasonable variation between German and Russian.
- Preserve natural speech pacing.
- Do not excessively accelerate narration to meet the original English timeline.
- If necessary, shorten redundant wording without removing essential scientific explanations.
- Avoid abrupt transitions or cutting off spoken sentences.

---

## 10. Typography and Unicode Support

German and Russian require additional character coverage beyond basic English text.

### German character support

Ensure correct rendering of:

`Ä Ö Ü ä ö ü ß ẞ`

### Russian character support

Ensure correct rendering of the complete Cyrillic alphabet, including:

`А Б В Г Д Е Ё Ж З И Й К Л М Н О П Р С Т У Ф Х Ц Ч Ш Щ Ъ Ы Ь Э Ю Я`

and all lowercase equivalents.

### Recommended fonts

Prefer the existing font if it fully supports German and Cyrillic text.

Otherwise, consider:

- Noto Sans
- Inter
- Roboto
- Open Sans
- Source Sans 3
- Noto Sans Display

Verify the actual installed font files and their glyph coverage before selecting a font.

Use a consistent font family across languages where practical.

Do not silently substitute an inappropriate system font.

### Encoding requirements

- Store localization files as UTF-8.
- Read and write text files using explicit UTF-8 encoding.
- Preserve German diacritics and Cyrillic characters.
- Preserve mathematical symbols and directional arrows.
- Avoid encoding corruption in FFmpeg, subtitle generation, terminal output, and image rendering.
- Use explicit font paths when required.
- Properly escape Windows file paths in rendering commands.

Verify that no rendered text contains:

- Unicode replacement characters: `�`
- Missing glyph boxes.
- Question marks replacing Cyrillic letters.
- Corrupted German umlauts.
- Broken punctuation.
- Incorrectly rendered mathematical symbols.

---

## 11. Adaptive Text Layout

German and Russian text may occupy substantially more screen space than equivalent English or Chinese text.

Implement language-aware adaptive text layout.

Requirements:

- Measure actual rendered text width using the selected font.
- Automatically wrap long headings.
- Support multi-line titles.
- Adjust font sizes within reasonable readability limits.
- Preserve consistent margins and padding.
- Resize information cards when necessary.
- Prevent overlapping text.
- Prevent clipped characters.
- Maintain visual hierarchy.
- Keep text within YouTube Shorts safe areas.
- Do not obscure important Earth or satellite illustrations.

Use natural phrase boundaries when wrapping German and Russian text.

Avoid:

- Splitting words inappropriately.
- Breaking German compound words arbitrarily.
- Leaving isolated words on separate lines.
- Splitting numerical values from their measurement units.
- Shrinking text to an unreadable size.

For long labels, allow stacked layouts instead of forcing the English single-line layout.

For example, the orbital decay sequence may use vertically arranged labels connected by arrows.

Preserve the cinematic and elegant appearance of the existing video.

---

## 12. Localized Subtitles

Generate independent subtitle tracks for German and Russian.

Requirements:

- Accurate transcription of the final narration.
- Phrase-level synchronization.
- Maximum two lines per caption.
- Natural linguistic line breaks.
- Large, readable typography.
- Consistent caption placement.
- High contrast against the background.
- Important scientific terms selectively highlighted.
- No overlapping subtitles.
- No English or Chinese subtitles in the new videos.
- No TTS-specific markup in displayed captions.

Reuse the existing caption animation and highlighting system if available.

Do not reuse the English subtitle timestamps without realignment.

Generate subtitle timing from the actual localized narration audio.

Export separate UTF-8 SRT files for each language.

If the existing project also uses ASS or another styled subtitle format, generate localized versions of those files as well.

Check subtitle timing throughout each completed video.

---

## 13. Preserve the Existing Cinematic Visual Theme

Use the same elegant night-sky visual identity as the existing videos.

Preserve the original color palette:

| Element              | Hex color |
| -------------------- | --------- |
| Primary night sky    | #142B49   |
| Secondary background | #23395D   |
| Gradient accent      | #365C85   |
| Atmospheric glow     | #86CDE8   |
| Primary text         | #F7FAFC   |
| Secondary text       | #D6E4F0   |
| Gravity indicator    | #F2C879   |
| Velocity indicator   | #70D6E8   |
| Satellite orbit      | #9DE2E6   |
| Information cards    | #304C70   |
| Borders              | #6485A3   |

Preserve:

- Midnight-blue and indigo gradients.
- Subtle star fields.
- Atmospheric haze.
- Realistic Earth visualization.
- Soft atmospheric glow.
- Consistent satellite appearance.
- Smooth orbital animations.
- Cinematic camera movements.
- Gentle scene transitions.
- Existing branding and logo placement.

Do not redesign the video for each language.

All four videos should clearly belong to the same educational series.

Only modify layouts where necessary to accommodate localized text or narration timing.

---

## 14. Background Music and Audio Mixing

Reuse the existing licensed background music and sound effects.

Maintain the same overall audio atmosphere:

- Calm.
- Curious.
- Inspirational.
- Scientific.
- Cinematic but understated.

Adjust background music duration to match each language-specific video.

Requirements:

- Narration must remain clearly audible.
- Preserve existing audio normalization standards.
- Apply appropriate music ducking if supported.
- Avoid abrupt audio cuts.
- Use smooth fade-in and fade-out transitions.
- Avoid clipping or distortion.
- Maintain consistent loudness across both new videos.
- Synchronize sound effects with localized animation events.

Do not unnecessarily generate different background music for each language.

---

## 15. German and Russian Thumbnails

Generate a separately localized thumbnail for each video.

Reuse the existing thumbnail composition, Earth imagery, satellite graphics, glowing orbital trajectory, and night-sky theme.

### German thumbnail

Suggested main text:

WARUM FALLEN SIE NICHT?

Alternative shorter text:

WARUM BLEIBEN SIE OBEN?

Filename:

`starlink_orbit_thumbnail_de.png`

### Russian thumbnail

Suggested main text:

ПОЧЕМУ ОНИ НЕ ПАДАЮТ?

Alternative shorter text:

КАК ОНИ ДЕРЖАТСЯ НА ОРБИТЕ?

Filename:

`starlink_orbit_thumbnail_ru.png`

### Thumbnail requirements

- Preserve existing dimensions and aspect ratio.
- Use large, high-contrast text.
- Use the same premium cinematic style.
- Support German and Cyrillic characters.
- Avoid overcrowding.
- Keep the main satellite and Earth visible.
- Preserve consistent branding.
- Ensure readability on mobile devices.

If the main title is too long, use the shorter alternative or adapt the layout.

---

## 16. Localized YouTube Metadata

Generate complete, independent YouTube metadata files.

### German metadata

**Suggested title:**

Warum fallen Starlink-Satelliten nicht auf die Erde? 🛰️

**Suggested description:**

Starlink-Satelliten umkreisen die Erde mit unglaublicher Geschwindigkeit. Doch warum fallen sie nicht einfach herunter?

In diesem kurzen Video erfährst du, wie Schwerkraft, Geschwindigkeit und Erdkrümmung zusammenwirken, damit Satelliten auf ihrer Umlaufbahn bleiben. Außerdem erklären wir, warum Satelliten gelegentlich ihre Triebwerke einsetzen müssen.

Entdecke die faszinierende Physik hinter Satelliten und Raumfahrt!

Bleib neugierig. Lerne weiter.

**Suggested hashtags:**

\#Starlink #SpaceX #Satelliten #Weltraum #Raumfahrt #Physik #Astronomie #Wissenschaft #EinfachErklärt #Shorts

**Suggested pinned comment:**

Wusstest du, dass Satelliten eigentlich ständig zur Erde fallen? Welche spannende Frage über den Weltraum sollen wir als Nächstes erklären? 🛰️

**Filename:**

`youtube_metadata_de.txt`

### Russian metadata

**Suggested title:**

Почему спутники Starlink не падают на Землю? 🛰️

**Suggested description:**

Спутники Starlink движутся вокруг Земли с невероятной скоростью. Но почему они не падают на поверхность нашей планеты?

В этом коротком видео вы узнаете, как гравитация, скорость и кривизна Земли помогают спутникам оставаться на орбите. Мы также объясним, зачем спутникам иногда приходится включать двигатели.

Откройте для себя удивительную физику космоса и спутников!

Не теряйте любознательности. Продолжайте учиться.

**Suggested hashtags:**

\#Starlink #SpaceX #Спутники #Космос #Физика #Астрономия #Наука #Орбита #ПростымиСловами #Shorts

**Suggested pinned comment:**

А вы знали, что спутники на самом деле постоянно падают к Земле? Какой ещё интересный вопрос о космосе разобрать в следующем видео? 🛰️

**Filename:**

`youtube_metadata_ru.txt`

Ensure that metadata files are encoded in UTF-8 and contain no corrupted characters.

---

## 17. Required Deliverables and Output Structure

Save the new deliverables under:

`C:\Projects\Video\output\starlink_orbit`

First inspect the existing EN/ZH directory structure.

If the project already uses separate language folders, follow the same convention.

Otherwise, use the following recommended organization:

```
C:\Projects\Video\output\starlink_orbit\
│
├── [Existing EN deliverables — unchanged]
├── [Existing ZH deliverables — unchanged]
│
├── de\
│   ├── Why_Starlink_Satellites_Stay_In_Orbit_DE.mp4
│   ├── narration_script_de.txt
│   ├── subtitles_de.srt
│   ├── starlink_orbit_thumbnail_de.png
│   ├── youtube_metadata_de.txt
│   ├── scene_timing_de.json
│   ├── narration_de.wav
│   ├── render_report_de.json
│   └── previews\
│
└── ru\
    ├── Why_Starlink_Satellites_Stay_In_Orbit_RU.mp4
    ├── narration_script_ru.txt
    ├── subtitles_ru.srt
    ├── starlink_orbit_thumbnail_ru.png
    ├── youtube_metadata_ru.txt
    ├── scene_timing_ru.json
    ├── narration_ru.wav
    ├── render_report_ru.json
    └── previews\
```

Use existing naming conventions when they differ from this suggested structure.

Additional requirements:

- Export actual scene timestamps in narration scripts.
- Preserve reusable narration audio.
- Include localized subtitle files.
- Include localized thumbnails.
- Include localized YouTube metadata.
- Preserve preview frames for all eight scenes.
- Preserve the existing scientific reference file.
- Update scientific references only if necessary.
- Provide all new source code and localization resources.
- Update the README with German and Russian rendering instructions.

Do not overwrite any existing English or Chinese deliverables.

---

## 18. Rendering Commands and Future Language Support

Extend the existing command-line interface or rendering entry point.

Support independently rendering:

- German only.
- Russian only.
- German and Russian together.
- All supported languages when explicitly requested.

For example, a conceptual interface might be:

```
python render_video.py --language de

python render_video.py --language ru

python render_video.py --languages de,ru

python render_video.py --languages all
```

These commands are illustrative.

Use the project's actual entry point and argument conventions.

Do not create an unnecessary second rendering interface if an appropriate one already exists.

Ensure:

- Rendering a single language does not trigger rendering other languages.
- Existing cached assets are reused when valid.
- Narration and subtitle caches are language-specific.
- Scene timing caches are language-specific.
- Localized graphics caches are language-specific.
- Voice configuration changes invalidate the appropriate audio cache.
- Shared assets are not duplicated unnecessarily.
- Errors in one language do not silently corrupt another language's output.
- Interrupted renders can be restarted safely.

Make future language additions straightforward.

Adding another language should ideally require only:

1. A localization file.
2. Voice configuration.
3. Optional font configuration.
4. Localized metadata.
5. A rendering command.

Avoid language-specific rendering branches unless they are genuinely necessary.

---

## 19. Preview and Quality Assurance

Before rendering both complete videos, generate localized preview frames for all eight scenes.

Inspect the previews visually.

### German and Russian language validation

- Narration sounds natural.
- Scientific meaning matches the original video.
- All headings are correctly localized.
- Subtitles match the spoken narration.
- German umlauts display correctly.
- Russian Cyrillic characters display correctly.
- Number formatting is correct.
- Metric measurements are used.
- No unintended English or Chinese text remains.
- No text is clipped or overlapping.
- No Unicode replacement characters appear.

### Scientific validation

- Gravity arrows point toward Earth's center.
- Velocity arrows remain tangent to the orbit.
- Orbital trajectories are scientifically accurate.
- Example altitude is clearly identified.
- Numerical values are consistent.
- Atmospheric drag is accurately explained.
- Thrusters are not shown firing continuously.
- Orbital decay and reentry remain scientifically plausible.
- Visual scaling disclaimers are localized where necessary.

### Visual validation

- Existing cinematic night-sky theme is preserved.
- Earth and satellite appearance remain consistent.
- Colors and gradients match the existing videos.
- Text is readable on mobile devices.
- Information cards accommodate localized text.
- Scene transitions are smooth.
- Branding remains consistent.
- Important graphics are not covered by subtitles.
- All content stays inside safe areas.

### Audio and timing validation

- Native-quality narration is used.
- No incorrect pronunciation of scientific terms.
- No clipped or incomplete sentences.
- Narration and animations are synchronized.
- Subtitles are synchronized.
- Music does not overpower narration.
- Scene durations accommodate natural speech.
- No excessive silence.
- No unnatural audio acceleration.
- Closing audio and visuals end cleanly.

### Technical validation

Use FFprobe or the existing validation tools to confirm:

- Video resolution: 1080 × 1920.
- Aspect ratio: 9:16.
- Video codec: H.264.
- Audio codec: AAC.
- Expected frame rate.
- Valid video and audio streams.
- Duration does not exceed 120 seconds.
- Video is playable.
- No corrupted frames or encoding errors.
- Subtitle timestamps are valid and monotonic.
- Subtitle end timestamps do not exceed video duration.
- Required deliverables exist and are nonempty.

Verify that the English and Chinese output files remain unchanged.

Where practical, record their file sizes and SHA-256 checksums before implementation and compare them after rendering the new versions.

---

## 20. Final Execution Instructions

Complete the task in the following order:

1. Inspect the existing Starlink video project.
2. Inspect the completed English and Chinese outputs.
3. Identify the existing multilingual architecture.
4. Preserve existing output files.
5. Add German language configuration.
6. Add Russian language configuration.
7. Add localized narration scripts.
8. Add localized on-screen text.
9. Configure native German and Russian TTS voices.
10. Generate and inspect voice samples.
11. Validate font coverage and UTF-8 encoding.
12. Implement adaptive multilingual text layout where required.
13. Generate narration audio for all German and Russian scenes.
14. Calculate language-specific scene timings.
15. Generate synchronized subtitles.
16. Synchronize animations with localized narration.
17. Generate localized preview frames.
18. Inspect previews and correct layout issues.
19. Render the complete German video.
20. Render the complete Russian video.
21. Generate localized thumbnails.
22. Generate localized YouTube metadata.
23. Validate both completed videos.
24. Verify that existing EN/ZH deliverables remain unchanged.
25. Update the README and rendering instructions.
26. Provide a final implementation and rendering report.

Do not stop after creating localization files or generating source code.

The task is complete only when both new MP4 videos have been successfully rendered and validated, or when a specific technical blocker has been identified and clearly reported.

---

## 21. Final Completion Report

At the end of implementation, provide a concise report containing:

### Implementation summary

- Files created.
- Files modified.
- Shared components reused.
- New localization features.
- Font selection.
- TTS provider and selected voices.
- Any technical issues encountered and how they were resolved.

### Video rendering summary

Provide the actual results in a table:

| Property         | German (DE)       | Russian (RU)      |
| ---------------- | ----------------- | ----------------- |
| Output video     | Actual path       | Actual path       |
| Duration         | Actual duration   | Actual duration   |
| Resolution       | Actual resolution | Actual resolution |
| Frame rate       | Actual frame rate | Actual frame rate |
| TTS voice        | Actual voice      | Actual voice      |
| File size        | Actual size       | Actual size       |
| Subtitles        | Validation result | Validation result |
| Thumbnail        | Actual path       | Actual path       |
| Metadata         | Actual path       | Actual path       |
| Rendering status | Actual result     | Actual result     |
| QA status        | Actual result     | Actual result     |

Also confirm:

- Existing English video preserved.
- Existing Chinese video preserved.
- Existing English and Chinese deliverables unchanged.
- All eight scenes included in both new videos.
- All localized text rendered correctly.
- Scientific content preserved.
- German and Russian videos ready for manual YouTube upload.

Provide the exact commands needed to regenerate each new video.

Do not upload or publish anything to YouTube automatically.

Do not claim successful completion unless the required files have actually been generated and validated.

---

## Final Goal

Extend the existing Starlink educational video project into a maintainable four-language video-production system supporting English, Chinese, German, and Russian.

The two new videos must feel like native-language productions of the same high-quality educational YouTube Short, preserving the original cinematic visuals, scientifically accurate animations, elegant typography, and engaging narration.

The central scientific takeaway must remain identical across all languages:

**German:**

Satelliten bleiben auf ihrer Umlaufbahn, weil die Schwerkraft ihre schnelle Seitwärtsbewegung ständig zu einer Bahn um die Erde krümmt.

**Russian:**

Спутники остаются на орбите, потому что гравитация постоянно искривляет траекторию их быстрого движения, заставляя их двигаться вокруг Земли.

Prioritize production quality, scientific accuracy, natural localization, reusable architecture, and preservation of the completed English and Chinese videos.

## **Recommended output**

After Codex completes the task, you should have four videos sharing the same visual identity.

[Surveillance spatiale - ArianeGroup](https://images.openai.com/static-rsc-4/5Bz8vAJ-uR76uk0NpiRkvKiIbtjKlovI3JmBhRW7VoYAWj49N2kdLP_vihCXhl96OyeYKObywSUdpT7nNgR5-BEsiBQ3p4pMybVQ2CT0w1KsFY_GA95nju9ujoeP1wPS3Pv_N4tPUiN0a2dFM27_KKEYyOETQUQo3Y1mr6sUWd4?purpose=inline)

**🇺🇸 English (EN)**

Why Do Starlink Satellites Stay in Orbit?

&#x20;Already completed

[Custom MRAM Solutions for Extreme Environments | Everspin](https://images.openai.com/static-rsc-4/wQsU-tWgeG3JJ99NlZcpCpl3g5nPSAwZWCTsIIuR8R33QeHRYL9sEhSGH71YbA9Ee4NkG69ctyqN-bRjfelZvRpvPr5isZqyC7HlKs0o3_I9-YfmcbdFLf1hs13UyCLqLT3Bue0tHXQbsJatFN30B4o1e7J_MERqr1RkClyg8c8?purpose=inline)

**🇨🇳 Chinese (ZH)**

为什么星链卫星能保持在轨道上？

&#x20;Already completed

[Earth Wallpaper For iPhone - PixelsTalk](https://images.openai.com/static-rsc-4/XjP-O3DrgB1aB9nHYDC_1H2CRK7Do3Lqvyxy7T8x0ZgeeNhSIF8rw_q_jNTCz-tlKRKN9FD7tuN5fTZEQPIkK5P2Of97ApxXKRQ-cMeL0mYFTMpGt-yIiNkDiYvcqvxOOjFNkeOVkS25sW-_1DDZGNEcOOb-7CoLpJfEHG-hIMY?purpose=inline)

**🇩🇪 German (DE)**

Warum bleiben Starlink-Satelliten in ihrer Umlaufbahn?

New — to be generated

[Super Resolution | Aetosky](https://images.openai.com/static-rsc-4/sAmCyFSnHhKqWB-MoX13txj2gnDbI2MrxAoAn24jt6gIJCLJKoSkVkp45DjijIQbU7qzpZexVMiFnm7_2p7OKz971oCR5rfhpDl3zisjuBulA6kQIh-nPJUzR7WVq-TL4DHbo_FW1GG5mU0ipn7vk_omYyFN2cbQk0n_K93ACPE?purpose=inline)

**🇷🇺 Russian (RU)**

Почему спутники Starlink остаются на орбите?

New — to be generated

Illustrative visual references. The actual videos should reuse your existing visual assets.

## **Why this approach is recommended**

The most important improvements in this extension are:

| Improvement                    | Benefit                                                            |
| ------------------------------ | ------------------------------------------------------------------ |
| Shared rendering engine        | Avoids maintaining four separate codebases                         |
| Language-specific timelines    | More natural narration and accurate animation synchronization      |
| Adaptive text layout           | Prevents long German and Russian text from overflowing             |
| UTF-8 and font validation      | Prevents corrupted characters and missing glyphs                   |
| Metric-only localization       | More natural for German and Russian audiences                      |
| Language-specific caching      | Prevents accidental reuse of another language's audio              |
| Output protection              | Keeps the completed EN/ZH videos intact                            |
| Extensible localization system | Makes adding French, Spanish, Japanese, and other languages easier |

**You only need to submit this one additional prompt to Codex.** There is no need to resubmit the original Starlink prompt.

I have not inspected your local source code or completed video files directly, so the suggested directory structure, rendering commands, and TTS configuration are intentionally adaptable. Codex is instructed to inspect and follow your actual implementation before making changes.

