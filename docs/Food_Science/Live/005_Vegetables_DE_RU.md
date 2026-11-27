
- **EN** — High vs Low Oxalate Vegetables: What Should You Eat?
- **ZH** — 哪些蔬菜草酸高？哪些相对较低？健康饮食科普
- **DE** — Gemüse mit viel oder wenig Oxalat: Was sollte man essen? *live*
- **RU** — В каких овощах много оксалатов, а в каких мало? *live*

---

Attached is the Codex prompt you created to generate the English and Chinese (EN/ZH) videos. Codex has finished creating the videos in this folder:

`C:\Projects\Video\output\Vegetable_Oxalates_Shorts`

Please create an additional prompt that adds German and Russian, so we can generate two more videos in those languages.

---
---

I've reviewed your attached `005_Vegetables.md` prompt. Following the same approach as the previous Spinach & Oxalates project, I recommend an **incremental localization prompt** that extends the existing project without regenerating the completed English and Chinese videos.

The German and Russian versions will preserve the original seven-scene storyboard:

| Scene | Topic                                | Approximate timing |
| ----- | ------------------------------------ | ------------------ |
| 1     | Introduction — High vs. low oxalates | 0–10s              |
| 2     | Higher-oxalate vegetables            | 10–28s             |
| 3     | Other vegetables worth checking      | 28–40s             |
| 4     | Lower-oxalate alternatives           | 40–56s             |
| 5     | How cooking reduces oxalates         | 56–72s             |
| 6     | Who should pay attention?            | 72–91s             |
| 7     | Conclusion and dietary balance       | 91–105s            |

The original warm ivory and sage-green theme, vegetable comparison cards, scientific animations, and target duration of 90–110 seconds will remain consistent.&#x20;

005_Vegetables.md



The following prompt includes complete German and Russian narration scripts, localized vegetable names, on-screen text, thumbnails, YouTube metadata, and implementation instructions.

**Suggested prompt filename:** `005_Vegetables_Add_DE_RU.md`

# Codex Prompt — Extend Vegetable Oxalates YouTube Shorts with German and Russian Versions

## 1. Project Overview

The existing Vegetable Oxalates educational video project has successfully produced two localized YouTube Shorts:

- EN — English (American English)
- ZH — Simplified Chinese (Mandarin)

The existing project is located at:

`C:\Projects\Video\output\Vegetable_Oxalates_Shorts`

Extend this project by adding two additional localized videos:

- **DE — German (de-DE)**
- **RU — Russian (ru-RU)**

The final project should support four independent language versions: EN, ZH, DE, and RU.

This is an incremental extension of an existing completed project, not a new video project.

The new videos must explain which vegetables contain relatively high or low amounts of oxalates, how cooking affects oxalate content, and how to make balanced dietary choices.

### Central educational message

**High oxalate does not mean unhealthy. The right dietary choices depend on individual needs, portion sizes, preparation methods, and overall nutritional balance.**

## 2. Mandatory Project Preservation Rules

Before making any changes, thoroughly inspect the existing project, including:

- Directory structure
- Source code and rendering pipeline
- Language configurations
- Shared scene definitions
- Narration scripts
- Text-to-speech engine and voice settings
- Subtitle generation
- Vegetable photographs and illustrations
- Vegetable comparison cards
- Scientific animations
- Cooking demonstrations
- Typography and background theme
- Thumbnail generation
- YouTube metadata
- Scientific reference document
- README and execution instructions

Use the completed English and Chinese videos as the visual and technical reference.

### Critical requirements

- Do not regenerate the English or Chinese videos.
- Do not overwrite existing EN or ZH deliverables.
- Do not delete or unnecessarily rename existing files.
- Do not unnecessarily regenerate shared visual assets.
- Do not introduce a separate rendering architecture for German and Russian.
- Preserve backward compatibility with existing language configurations.
- Make only the necessary changes to support the additional languages.
- Record SHA-256 checksums of existing EN and ZH final videos before implementation and verify that they remain unchanged afterward.

If the previous `Spinach_Oxalates_Shorts` project already supports German and Russian, inspect and reuse its successful multilingual implementation where practical, including fonts, voice configurations, adaptive text layout, subtitle generation, and rendering commands.

Do not modify the previous spinach project.

Adapt all implementation details to the actual existing project structure.

## 3. Technical Specifications

| Property         | Requirement                              |
| ---------------- | ---------------------------------------- |
| Platform         | YouTube Shorts                           |
| Languages        | German and Russian                       |
| Locales          | de-DE and ru-RU                          |
| Aspect ratio     | Vertical 9:16                            |
| Resolution       | 1080 × 1920                              |
| Frame rate       | 30 fps                                   |
| Target duration  | 90–110 seconds                           |
| Maximum duration | 120 seconds                              |
| Narration        | Native-sounding, language-specific       |
| Subtitles        | Same language as narration               |
| Visual style     | Premium, clean, modern, friendly         |
| Background       | Warm ivory and soft sage-green gradients |
| Video format     | MP4                                      |
| Video codec      | H.264                                    |
| Audio codec      | AAC                                      |
| Text encoding    | UTF-8                                    |

Match the existing English and Chinese videos as closely as possible in visual quality, animation style, audio quality, and overall presentation.

Each video must be independently understandable.

Do not create a combined multilingual video.

---

# PART A — GERMAN VIDEO (DE)

## 4. German Language Requirements

Language: Standard German (Hochdeutsch)

Locale: `de-DE`

Voice characteristics:

- Native-sounding German speaker
- Clear and precise pronunciation
- Warm, friendly, and knowledgeable
- Professional but approachable
- Slightly energetic
- Natural conversational rhythm
- No robotic delivery
- No exaggerated regional accent

Use natural German suitable for a general adult audience.

Avoid mechanical translations from English and unnecessarily complicated medical terminology.

### Video title

**Welche Gemüsesorten enthalten viel Oxalat? Was sollte man essen?**

## 5. German Narration and Storyboard

Preserve the existing seven-scene storyboard.

The scene timings below are approximate. Adjust them according to the actual generated German narration.

### Scene 1 — Hook (0–10 seconds)

**Narration:**

„Nicht jedes Gemüse enthält gleich viel Oxalat. Manche Sorten enthalten deutlich mehr als andere. Doch welches Gemüse eignet sich, wenn man auf seine Oxalataufnahme achten muss?“

**On-screen text:**

- WELCHES GEMÜSE ENTHÄLT VIEL OXALAT?
- Viel oder wenig Oxalat?

**Visuals:**

- Reuse the existing colorful collection of fresh vegetables.
- Divide the vegetables into two visual groups.
- Use muted amber and sage-green accents.
- Preserve the existing gentle zoom and smooth transitions.

### Scene 2 — Higher-Oxalate Vegetables (10–28 seconds)

**Narration:**

„Zu den Gemüsesorten mit relativ hohem Oxalatgehalt gehören Spinat, Mangold, Rote-Bete-Blätter und Amarantblätter. Sie sind reich an Nährstoffen. Wer jedoch seine Oxalataufnahme begrenzen muss, sollte auf die Portionsgröße und die Häufigkeit des Verzehrs achten.“

**On-screen heading:**

RELATIV HOHER OXALATGEHALT

**Vegetable cards:**

1. Spinat
2. Mangold
3. Rote-Bete-Blätter
4. Amarantblätter

**Additional text:**

- Nährstoffreich
- Portionsgröße beachten

**Visuals:**

Reuse the four existing vegetable cards and realistic vegetable images.

Use muted amber category labels.

Do not use red warning symbols or imply that these vegetables are unhealthy.

### Scene 3 — Other Vegetables Worth Checking (28–40 seconds)

**Narration:**

„Auch Okra, Rote Bete, Süßkartoffeln und Kartoffeln können zur Oxalataufnahme beitragen. Der Gehalt hängt jedoch von der Sorte, der Zubereitung und der Portionsgröße ab.“

**On-screen heading:**

OXALATGEHALT KANN VARIIEREN

**Vegetable cards:**

1. Okra
2. Rote Bete
3. Süßkartoffeln
4. Kartoffeln

**Additional text:**

Sorte · Zubereitung · Portionsgröße

**Visuals:**

Reuse the existing four vegetable cards.

Do not classify all four vegetables as universally high in oxalates.

Use a neutral category treatment to communicate variability.

### Scene 4 — Lower-Oxalate Alternatives (40–56 seconds)

**Narration:**

„Wer Gemüse mit weniger Oxalat sucht, kann beispielsweise Kohl, Brokkoli, Blumenkohl, Gurken, Zucchini und viele Blattsalate wählen. Diese Sorten bringen außerdem wertvolle Abwechslung auf den Speiseplan.“

**On-screen heading:**

GEMÜSE MIT WENIGER OXALAT

**Vegetable cards:**

1. Kohl
2. Brokkoli
3. Blumenkohl
4. Gurke
5. Zucchini
6. Blattsalat

If the existing cabbage image specifically depicts white cabbage, use the more precise label „Weißkohl“.

**Additional text:**

Mehr Vielfalt auf dem Teller

**Visuals:**

Reuse the existing six vegetable cards and soft sage-green accents.

Do not imply that every lettuce variety has identical oxalate content.

### Scene 5 — Can Cooking Reduce Oxalates? (56–72 seconds)

**Narration:**

„Auch die Zubereitung spielt eine Rolle. Kocht man Blattgemüse wie Spinat in Wasser und gießt das Kochwasser anschließend weg, lässt sich ein Teil der löslichen Oxalate entfernen. Wie viel, hängt vom Gemüse und der Kochdauer ab.“

**On-screen text:**

1. In Wasser kochen
2. Kochwasser wegschütten
3. Weniger lösliche Oxalate

**Additional text:**

Die Wirkung hängt von der Zubereitung ab.

**Visuals:**

Reuse the existing animation showing:

- Spinach entering boiling water
- Soluble oxalates moving from the leaves into the water
- Cooking water being discarded
- A partial reduction in soluble oxalates

Do not imply that all oxalates disappear.

### Scene 6 — Who Needs to Be Careful? (72–91 seconds)

**Narration:**

„Für die meisten gesunden Menschen ist eine abwechslungsreiche Gemüseauswahl wichtiger als das Vermeiden von Oxalaten. Wer bereits Kalziumoxalat-Nierensteine hatte, sollte sich individuell beraten lassen. Auch ausreichend Kalzium zu den Mahlzeiten und genügend Flüssigkeit können wichtig sein.“

**On-screen text:**

Card 1:

- GESUNDE MENSCHEN
- Gemüsevielfalt genießen

Card 2:

- BEI NIERENSTEINEN
- Individuelle Beratung

**Supporting icons and labels:**

- Ausgewogene Ernährung
- Ausreichend Kalzium
- Genügend trinken

**Visuals:**

Reuse the existing balanced information cards, calcium icon, water icon, and kidney illustration.

Maintain a reassuring, non-alarmist tone.

Do not recommend reducing dietary calcium.

### Scene 7 — Conclusion (91–105 seconds)

**Narration:**

„Ein hoher Oxalatgehalt bedeutet nicht, dass ein Gemüse ungesund ist. Entscheidend sind die passende Auswahl, die Portionsgröße und die Zubereitung. Genieße Gemüse abwechslungsreich und achte auf eine ausgewogene Ernährung!“

**On-screen text:**

- VIEL OXALAT ≠ UNGESUND

Then:

- VIELFALT. BALANCE. BEWUSSTE AUSWAHL.

**Call to action:**

Jetzt abonnieren

**Visuals:**

Reuse the existing colorful vegetable plate and closing animation.

---

# PART B — RUSSIAN VIDEO (RU)

## 6. Russian Language Requirements

Language: Standard Russian

Locale: `ru-RU`

Voice characteristics:

- Native-sounding Russian speaker
- Clear pronunciation and correct word stress
- Warm and knowledgeable
- Friendly and professional
- Slightly energetic
- Natural conversational rhythm
- No robotic delivery

Use natural contemporary Russian.

Avoid awkward literal translations, unnecessarily formal expressions, and overly complicated medical terminology.

### Video title

**В каких овощах много оксалатов, а в каких мало?**

## 7. Russian Narration and Storyboard

Preserve the existing seven-scene storyboard.

Adjust scene timings according to the actual generated Russian narration.

### Scene 1 — Hook (0–10 seconds)

**Narration:**

«В разных овощах содержится разное количество оксалатов. В одних их довольно много, в других — значительно меньше. Какие овощи выбрать, если нужно ограничить потребление оксалатов?»

**On-screen text:**

- В КАКИХ ОВОЩАХ МНОГО ОКСАЛАТОВ?
- Больше или меньше?

**Visuals:**

Reuse the existing colorful vegetable collection, two-group comparison, and introductory animation.

### Scene 2 — Higher-Oxalate Vegetables (10–28 seconds)

**Narration:**

«К овощам с относительно высоким содержанием оксалатов относятся шпинат, мангольд, свекольная ботва и листья амаранта. Они богаты полезными веществами. Но если вам рекомендовано ограничить оксалаты, важно учитывать размер порций и частоту употребления.»

**On-screen heading:**

ОТНОСИТЕЛЬНО МНОГО ОКСАЛАТОВ

**Vegetable cards:**

1. Шпинат
2. Мангольд
3. Свекольная ботва
4. Листья амаранта

**Additional text:**

- Богаты питательными веществами
- Учитывайте размер порций

**Visuals:**

Reuse the existing four vegetable cards and muted amber category labels.

Do not use alarming warning graphics.

### Scene 3 — Other Vegetables Worth Checking (28–40 seconds)

**Narration:**

«Бамия, свёкла, батат и картофель тоже могут быть источниками оксалатов. Однако их количество зависит от сорта, способа приготовления и размера порции.»

**On-screen heading:**

СОДЕРЖАНИЕ ОКСАЛАТОВ МОЖЕТ РАЗЛИЧАТЬСЯ

**Vegetable cards:**

1. Бамия
2. Свёкла
3. Батат
4. Картофель

**Additional text:**

Сорт · Приготовление · Размер порции

**Visuals:**

Reuse the existing four vegetable cards.

Avoid labeling all these foods as universally high in oxalates.

### Scene 4 — Lower-Oxalate Alternatives (40–56 seconds)

**Narration:**

«Если вам нужны овощи с меньшим содержанием оксалатов, обратите внимание на капусту, брокколи, цветную капусту, огурцы, кабачки и многие виды листового салата. Они помогут сделать рацион разнообразнее.»

**On-screen heading:**

ОВОЩИ С МЕНЬШИМ СОДЕРЖАНИЕМ ОКСАЛАТОВ

**Vegetable cards:**

1. Капуста
2. Брокколи
3. Цветная капуста
4. Огурец
5. Кабачок
6. Листовой салат

If the existing cabbage image specifically depicts white cabbage, use «Белокочанная капуста».

**Additional text:**

Больше разнообразия в рационе

**Visuals:**

Reuse the existing six vegetable cards and sage-green accents.

### Scene 5 — Can Cooking Reduce Oxalates? (56–72 seconds)

**Narration:**

«Способ приготовления тоже имеет значение. Если отварить листовые овощи, например шпинат, а затем слить воду, можно удалить часть растворимых оксалатов. Результат зависит от вида овощей и времени приготовления.»

**On-screen text:**

1. Отварите в воде
2. Слейте воду
3. Меньше растворимых оксалатов

**Additional text:**

Результат зависит от способа приготовления.

**Visuals:**

Reuse the existing boiling-water animation and the scientific visualization of soluble oxalates moving into the water.

Show the cooking water being discarded.

Do not imply complete oxalate removal.

### Scene 6 — Who Needs to Be Careful? (72–91 seconds)

**Narration:**

«Для большинства здоровых людей разнообразие овощей важнее, чем отказ от оксалатов. Но если у вас уже были камни в почках из оксалата кальция, стоит получить индивидуальные рекомендации. Достаточное количество кальция с пищей и жидкости также может быть важно.»

**On-screen text:**

Card 1:

- ЗДОРОВЫЕ ЛЮДИ
- Разнообразное питание

Card 2:

- ПРИ КАМНЯХ В ПОЧКАХ
- Индивидуальные рекомендации

**Supporting icons and labels:**

- Сбалансированное питание
- Достаточно кальция
- Достаточно жидкости

**Visuals:**

Reuse the existing information cards and supporting scientific illustrations.

Avoid frightening medical imagery.

Do not recommend restricting dietary calcium.

### Scene 7 — Conclusion (91–105 seconds)

**Narration:**

«Помните: высокое содержание оксалатов не делает овощи вредными. Важно учитывать свои потребности, размер порций и способ приготовления. Питайтесь разнообразно и наслаждайтесь овощами!»

**On-screen text:**

- МНОГО ОКСАЛАТОВ ≠ ВРЕДНО

Then:

- РАЗНООБРАЗИЕ. БАЛАНС. РАЗУМНЫЙ ВЫБОР.

**Call to action:**

Подписывайтесь!

**Visuals:**

Reuse the existing colorful vegetable plate and closing animation.

---

# PART C — SHARED LOCALIZATION AND IMPLEMENTATION

## 8. Vegetable Translation Reference

Use the following terminology consistently throughout narration, subtitles, vegetable cards, thumbnails, and metadata.

### Higher-oxalate vegetables

| English         | German            | Russian          |
| --------------- | ----------------- | ---------------- |
| Spinach         | Spinat            | Шпинат           |
| Swiss chard     | Mangold           | Мангольд         |
| Beet greens     | Rote-Bete-Blätter | Свекольная ботва |
| Amaranth greens | Amarantblätter    | Листья амаранта  |

### Vegetables with variable oxalate content

| English        | German        | Russian   |
| -------------- | ------------- | --------- |
| Okra           | Okra          | Бамия     |
| Beets          | Rote Bete     | Свёкла    |
| Sweet potatoes | Süßkartoffeln | Батат     |
| Potatoes       | Kartoffeln    | Картофель |

### Generally lower-oxalate alternatives

| English     | German     | Russian         |
| ----------- | ---------- | --------------- |
| Cabbage     | Kohl       | Капуста         |
| Broccoli    | Brokkoli   | Брокколи        |
| Cauliflower | Blumenkohl | Цветная капуста |
| Cucumber    | Gurke      | Огурец          |
| Zucchini    | Zucchini   | Кабачок         |
| Lettuce     | Blattsalat | Листовой салат  |

### Additional research terminology

If these vegetables appear in the existing scientific reference document or supporting resources, use the following translations.

Do not automatically add them to the seven-scene storyboard.

| English        | German           | Russian        |
| -------------- | ---------------- | -------------- |
| Purslane       | Portulak         | Портулак       |
| Rhubarb stalks | Rhabarberstiele  | Черешки ревеня |
| Bamboo shoots  | Bambussprossen   | Побеги бамбука |
| Parsley        | Petersilie       | Петрушка       |
| Water spinach  | Wasserspinat     | Водяной шпинат |
| Chinese chives | Schnittknoblauch | Джусай         |
| Bell peppers   | Gemüsepaprika    | Сладкий перец  |
| Mushrooms      | Pilze            | Грибы          |

### Scientific terminology

| English            | German                | Russian                    |
| ------------------ | --------------------- | -------------------------- |
| Oxalates           | Oxalate               | Оксалаты                   |
| Oxalic acid        | Oxalsäure             | Щавелевая кислота          |
| Soluble oxalates   | Lösliche Oxalate      | Растворимые оксалаты       |
| Insoluble oxalates | Unlösliche Oxalate    | Нерастворимые оксалаты     |
| Total oxalate      | Gesamtoxalat          | Общее содержание оксалатов |
| Calcium            | Kalzium               | Кальций                    |
| Kidney stones      | Nierensteine          | Камни в почках             |
| Calcium oxalate    | Kalziumoxalat         | Оксалат кальция            |
| Blanching          | Blanchieren           | Бланширование              |
| Portion size       | Portionsgröße         | Размер порции              |
| Balanced diet      | Ausgewogene Ernährung | Сбалансированное питание   |

Use grammatically appropriate inflections when these terms appear in complete sentences.

## 9. Scientific Accuracy — Mandatory

Inspect and reuse the existing scientific reference document:

`oxalate_research_sources.md`

Verify that all German and Russian classifications and explanations remain consistent with the verified scientific evidence.

The two new videos must communicate the same essential concepts as the existing English and Chinese versions:

1. Different vegetables contain different amounts of oxalates.
2. Spinach, Swiss chard, beet greens, and amaranth greens are examples of relatively high-oxalate leafy vegetables.
3. Okra, beets, sweet potatoes, and potatoes may contribute oxalates, but their content varies.
4. Cabbage, broccoli, cauliflower, cucumber, zucchini, and many lettuces are generally lower-oxalate alternatives.
5. Oxalate content varies by variety, preparation, serving size, and analytical method.
6. Boiling certain vegetables and discarding the water can reduce soluble oxalates.
7. Adequate dietary calcium and hydration can matter for people susceptible to calcium oxalate kidney stones.
8. Most healthy people do not need to avoid nutritious vegetables simply because they contain oxalates.
9. People with a history of calcium oxalate kidney stones may benefit from individualized dietary advice.
10. Dietary variety and balance are more important than unnecessarily restrictive eating.

### Scientific restrictions

- Do not present high-oxalate vegetables as inherently unhealthy.
- Do not describe lower-oxalate vegetables as universally safe for every medical condition.
- Do not invent exact oxalate concentrations.
- Do not introduce unsupported numerical comparisons.
- Do not mix raw and cooked measurements misleadingly.
- Do not mix per-serving and per-100-gram measurements without clarification.
- Do not confuse soluble oxalates with total oxalates.
- Do not claim that boiling removes all oxalates.
- Do not recommend restricting dietary calcium.
- Do not recommend calcium supplements without individualized medical guidance.
- Do not imply that eating vegetables normally causes kidney stones.
- Do not suggest that everyone needs a low-oxalate diet.
- Do not use frightening medical imagery.
- Do not show or recommend rhubarb leaves as edible.

If additional verification is required, consult reputable sources such as:

- National Kidney Foundation
- NIDDK
- USDA FoodData Central, where relevant
- Harvard-affiliated oxalate food resources, where accessible
- Peer-reviewed food composition studies
- Clinical kidney stone dietary guidelines

If reliable comparable numerical measurements are unavailable, retain qualitative classifications.

If the existing research document does not support a classification, correct the new localized content and document the reason.

Do not silently overwrite or regenerate the completed EN and ZH videos.

## 10. Visual Design — Preserve the Existing Identity

The German and Russian videos must look like localized editions of the existing English and Chinese videos.

Reuse:

- Background gradients
- Color palette
- Vegetable photographs
- Vegetable card components
- Scientific illustrations
- Cooking animations
- Comparison layouts
- Scene transitions
- Information cards
- Calcium and hydration icons
- Opening and closing animations
- Background music, if present and properly licensed
- Existing branding and logo placement, if present

### Original color palette

| Element               | Color               | Hex     |
| --------------------- | ------------------- | ------- |
| Main background       | Warm ivory          | #FAF9F6 |
| Secondary background  | Pale sage           | #F0F6EF |
| Gradient accent       | Soft mint           | #E5F2E8 |
| Primary text          | Deep charcoal green | #263B32 |
| Secondary text        | Muted gray-green    | #64756B |
| Lower-oxalate accent  | Fresh green         | #348A58 |
| Higher-oxalate accent | Muted amber         | #C58A3B |
| Scientific highlight  | Soft teal           | #4C9B91 |
| Cards                 | White               | #FFFFFF |
| Borders               | Pale gray-green     | #DFE8E0 |

If the completed EN and ZH videos use a refined version of this palette, prioritize the actual implemented theme.

### Vegetable comparison cards

Preserve the existing card design:

- Realistic vegetable photograph or illustration
- Correct localized vegetable name
- Appropriate category label
- Rounded corners
- Consistent spacing
- Subtle shadows
- Smooth entrance animations

Use muted amber for relatively higher oxalate content and sage green for generally lower oxalate content.

These colors represent educational categories, not danger or safety labels.

### Vegetable identification

Verify that:

- Swiss chard is not confused with spinach.
- Beet greens are not confused with beetroot.
- Amaranth greens are correctly identified.
- Sweet potatoes are not confused with ordinary potatoes.
- Cabbage labels match the actual cabbage variety shown.
- Lettuce labels match the actual imagery.
- Rhubarb leaves are never presented as edible.
- Every localized vegetable name matches its image.

Do not regenerate existing vegetable imagery unless an asset is missing, incorrectly identified, or otherwise unsuitable.

## 11. German and Russian Typography

### German typography

Prefer the existing English font family if it supports German characters.

Suitable fonts include:

- Inter
- Noto Sans
- Roboto
- Open Sans

Verify correct rendering of:

`ä ö ü Ä Ö Ü ß ẞ`

Pay particular attention to long German compound words, including:

- Rote-Bete-Blätter
- Amarantblätter
- Süßkartoffeln
- Oxalatgehalt
- Portionsgröße
- Kalziumoxalat-Nierensteine

### Russian typography

Use the existing font family if it provides complete Cyrillic support.

Otherwise, use a visually compatible font such as:

- Noto Sans
- Inter with Cyrillic support
- Roboto
- Open Sans

Verify correct rendering of the complete Russian alphabet, including:

`Ё ё Й й Ъ ъ Ы ы Ь ь Э э Ю ю Я я`

Pay particular attention to longer labels, including:

- Свекольная ботва
- Листья амаранта
- Цветная капуста
- Листовой салат
- Растворимые оксалаты

### Adaptive text layout

German and Russian text can be significantly longer than equivalent English text.

Implement or reuse adaptive text layout supporting:

- Automatic line wrapping
- Dynamic font sizing
- Text measurement before rendering
- Consistent alignment
- Adaptive vegetable card heights
- Adaptive information card heights
- Appropriate line spacing
- Minimum readable font sizes
- YouTube Shorts safe areas
- Correct subtitle positioning

For the six-card vegetable comparison in Scene 4, ensure that every vegetable name remains clearly readable.

Prefer concise wording, appropriate line breaks, and adaptive card layouts over excessive font-size reduction.

Do not allow:

- Clipped text
- Overlapping text
- Text extending outside cards
- Missing glyphs
- Unicode replacement characters such as `�`
- Empty-square characters
- Broken Unicode encoding
- Incorrect Cyrillic characters
- Unnatural word breaks
- Text obscured by YouTube Shorts interface elements

Do not transliterate Russian text into Latin characters.

Use UTF-8 throughout the entire text-processing pipeline.

## 12. Voiceover Generation

Inspect and reuse the existing text-to-speech engine.

If the previous Spinach Oxalates project already has successful German and Russian voice configurations, reuse those voices where possible to maintain consistency across the educational video series.

### Voice configuration

| Language | Locale | Voice                   |
| -------- | ------ | ----------------------- |
| German   | de-DE  | Native-sounding German  |
| Russian  | ru-RU  | Native-sounding Russian |

Keep voice selection configurable.

Do not hard-code provider-specific voice identifiers throughout the rendering code.

### German pronunciation checks

Verify pronunciation of:

- Oxalate
- Oxalsäure
- Mangold
- Amarant
- Rote Bete
- Süßkartoffeln
- Kalziumoxalat
- Nierensteine
- Blanchieren

### Russian pronunciation checks

Verify pronunciation and word stress for:

- Оксалаты
- Щавелевая кислота
- Мангольд
- Амарант
- Бамия
- Батат
- Свёкла
- Кальций
- Оксалат кальция
- Бланширование

If the TTS engine supports SSML or pronunciation dictionaries, use them where necessary.

Keep pronunciation annotations separate from visible subtitle text.

### Audio quality

- Match the existing narration loudness.
- Maintain consistent audio quality.
- Prevent clipping and distortion.
- Keep background music below the narration.
- Preserve natural pauses.
- Avoid excessive speech acceleration.
- Do not use translated subtitles as a substitute for localized narration.

## 13. Dynamic Scene Timing

Do not force German and Russian narration into the exact English or Chinese timeline.

For each new language:

1. Generate narration audio for each scene.
2. Measure actual audio duration.
3. Calculate the corresponding scene duration.
4. Adjust animation timing to match narration.
5. Synchronize vegetable card appearances with spoken vegetable names.
6. Synchronize scientific animations with the relevant explanations.
7. Generate subtitles using the actual narration timeline.
8. Assemble the complete video.

### Important synchronization requirement

When the narrator mentions a vegetable, its corresponding card should appear or become highlighted at the appropriate moment.

For example, in the German higher-oxalate scene:

- „Spinat“ — highlight the spinach card.
- „Mangold“ — highlight the Swiss chard card.
- „Rote-Bete-Blätter“ — highlight the beet greens card.
- „Amarantblätter“ — highlight the amaranth greens card.

Apply the equivalent synchronization to Russian narration.

Reuse the existing animation behavior where it already supports this.

### Duration requirements

- Target duration: 90–110 seconds
- Maximum duration: 120 seconds

A slightly longer video is preferable to unnaturally accelerated narration.

If a script exceeds 120 seconds, carefully shorten redundant wording while preserving the essential scientific meaning.

## 14. Subtitle Generation

Create separate subtitle files:

- `vegetable_oxalates_de.srt`
- `vegetable_oxalates_ru.srt`

Requirements:

- Synchronize subtitles with the actual narration.
- Use phrase-by-phrase timing.
- Use no more than two lines per caption.
- Preserve natural German and Russian punctuation.
- Break lines at meaningful phrase boundaries.
- Keep captions readable on smartphones.
- Highlight important terms selectively.
- Match the existing subtitle style.
- Avoid overlapping vegetable names and comparison cards.
- Avoid overlapping scientific illustrations.
- Save all subtitle files using UTF-8 encoding.
- Ensure that final subtitle text matches the actual spoken narration.

Generate burned-in subtitles if that is the approach used by the existing English and Chinese videos.

Retain the standalone SRT files.

## 15. Localization Architecture

Extend the existing language configuration to support:

| Language code | Locale | Language name |
| ------------- | ------ | ------------- |
| en            | en-US  | English       |
| zh            | zh-CN  | 简体中文          |
| de            | de-DE  | Deutsch       |
| ru            | ru-RU  | Русский       |

Preserve the existing internal EN and ZH identifiers if they differ from this example.

Keep language-specific content separate from shared rendering logic.

Language-specific resources should include:

- Narration scripts
- Scene headings
- Vegetable names
- Oxalate category labels
- Information card labels
- Cooking instructions
- Subtitles
- Closing text
- Call-to-action text
- Voice configuration
- Thumbnail text
- YouTube metadata
- Typography configuration

Share the following components:

- Vegetable imagery
- Scene templates
- Theme configuration
- Background gradients
- Scientific illustrations
- Animations
- Audio processing
- Rendering pipeline

Ensure that all visible text is localized, including labels embedded in scientific illustrations and animations.

Do not leave unintended English or Chinese text visible in either new video.

Preserve existing brand names and logos where appropriate.

### Rendering commands

Where compatible with the existing architecture, support language-specific rendering commands similar to:

```
python render.py --language de
python render.py --language ru
```

Also support rendering both new languages in a single execution, if practical:

```
python render.py --languages de ru
```

These commands are illustrative. Adapt them to the actual existing command-line interface.

Do not make rendering all four languages a requirement for generating the two new videos.

## 16. Suggested Project Structure

Extend the existing project without moving or renaming completed EN and ZH deliverables.

```
Vegetable_Oxalates_Shorts/
├── scripts/
│   ├── narration_en.txt
│   ├── narration_zh.txt
│   ├── narration_de.txt
│   └── narration_ru.txt
├── subtitles/
│   ├── vegetable_oxalates_en.srt
│   ├── vegetable_oxalates_zh.srt
│   ├── vegetable_oxalates_de.srt
│   └── vegetable_oxalates_ru.srt
├── assets/
│   ├── vegetables/
│   ├── illustrations/
│   └── audio/
│       ├── de/
│       └── ru/
├── config/
│   ├── theme.py
│   ├── scenes.py
│   └── languages/
│       ├── en.json
│       ├── zh.json
│       ├── de.json
│       └── ru.json
├── thumbnails/
│   ├── thumbnail_en.png
│   ├── thumbnail_zh.png
│   ├── thumbnail_de.png
│   └── thumbnail_ru.png
├── metadata/
│   ├── youtube_metadata_en.txt
│   ├── youtube_metadata_zh.txt
│   ├── youtube_metadata_de.txt
│   └── youtube_metadata_ru.txt
├── output/
│   ├── english/
│   ├── chinese/
│   ├── german/
│   └── russian/
├── oxalate_research_sources.md
├── README.md
└── render.py
```

This structure is illustrative, not mandatory.

The actual existing implementation takes precedence.

---

# PART D — THUMBNAILS AND YOUTUBE METADATA

## 17. German Thumbnail

Suggested headline:

**VIEL ODER WENIG OXALAT?**

Secondary text:

**WELCHES GEMÜSE?**

Use:

- Attractive, colorful vegetable imagery
- Existing warm ivory and sage-green gradients
- Muted amber accents for higher-oxalate vegetables
- Sage-green accents for lower-oxalate vegetables
- Clear, bold typography
- Strong text hierarchy
- Excellent mobile readability
- Existing thumbnail dimensions and composition

Suggested filename:

`thumbnail_de.png`

## 18. Russian Thumbnail

Suggested headline:

**МНОГО ИЛИ МАЛО ОКСАЛАТОВ?**

Secondary text:

**КАКИЕ ОВОЩИ ВЫБРАТЬ?**

Use the same visual composition and design identity as the existing thumbnails.

Ensure that Cyrillic text fits naturally without excessive font-size reduction.

Suggested filename:

`thumbnail_ru.png`

### Thumbnail restrictions

- Do not use misleading good-versus-bad food comparisons.
- Do not use red crosses over nutritious vegetables.
- Do not use frightening medical imagery.
- Do not suggest that higher-oxalate vegetables are poisonous.
- Preserve the educational and balanced message.

## 19. German YouTube Metadata

### Title

Gemüse mit viel oder wenig Oxalat: Was sollte man essen?

### Description

Welche Gemüsesorten enthalten besonders viele Oxalate und welche vergleichsweise wenig?

Spinat, Mangold, Rote-Bete-Blätter und Amarantblätter enthalten relativ viele Oxalate. Kohl, Brokkoli, Blumenkohl, Gurken und andere Gemüsesorten sind dagegen häufig oxalatärmere Alternativen.

In diesem Video erfährst du:

- Welche Gemüsesorten relativ viele Oxalate enthalten.
- Welche Alternativen einen geringeren Oxalatgehalt haben.
- Wie Kochen in Wasser einen Teil der löslichen Oxalate entfernen kann.
- Warum Portionsgröße, Zubereitung und individuelle Bedürfnisse wichtig sind.
- Welche Rolle Kalzium und ausreichende Flüssigkeitszufuhr spielen können.

Ein hoher Oxalatgehalt bedeutet nicht automatisch, dass ein Lebensmittel ungesund ist. Eine abwechslungsreiche und ausgewogene Ernährung bleibt entscheidend.

Dieses Video dient der allgemeinen Gesundheitsaufklärung und ersetzt keine individuelle medizinische Beratung.

### Hashtags

\#Oxalate #Gemüse #GesundeErnährung #Ernährungswissen #Nierensteine #Oxalsäure #Lebensmittelwissenschaft #Gesundheit #Shorts

### Search tags

Oxalate, Oxalsäure, Gemüse, oxalatarmes Gemüse, oxalatreiches Gemüse, Spinat, Mangold, Brokkoli, Rote Bete, Nierensteine, Kalziumoxalat, gesunde Ernährung, Gemüse richtig zubereiten, Ernährung bei Nierensteinen, Ernährungswissen, Lebensmittelwissenschaft

### Video language

German (Germany) — `de-DE`

### Filename

`youtube_metadata_de.txt`

## 20. Russian YouTube Metadata

### Title

В каких овощах много оксалатов, а в каких мало?

### Description

Какие овощи содержат много оксалатов, а какие — сравнительно мало?

Шпинат, мангольд, свекольная ботва и листья амаранта содержат относительно много оксалатов. Капуста, брокколи, цветная капуста, огурцы и некоторые другие овощи обычно содержат их меньше.

В этом видео вы узнаете:

- В каких овощах относительно много оксалатов.
- Какие овощи содержат меньше оксалатов.
- Как варка в воде помогает удалить часть растворимых оксалатов.
- Почему важны размер порции, способ приготовления и индивидуальные потребности.
- Какую роль могут играть кальций и достаточное потребление жидкости.

Высокое содержание оксалатов не означает, что продукт вреден. Главное — разнообразное и сбалансированное питание.

Видео носит исключительно информационный характер и не заменяет индивидуальную медицинскую консультацию.

### Hashtags

\#Оксалаты #Овощи #ПравильноеПитание #ЗдоровоеПитание #КамниВПочках #ЩавелеваяКислота #НаукаОПитании #Здоровье #Shorts

### Search tags

оксалаты, щавелевая кислота, овощи, овощи с низким содержанием оксалатов, продукты с высоким содержанием оксалатов, шпинат, мангольд, брокколи, свёкла, камни в почках, оксалат кальция, правильное питание, здоровое питание, приготовление овощей, питание при камнях в почках, наука о питании

### Video language

Russian — `ru-RU`

### Filename

`youtube_metadata_ru.txt`

Save metadata using the same format and conventions as the existing EN and ZH metadata files.

Include relevant verified scientific source links in the descriptions if the existing project follows that practice.

---

# PART E — DELIVERABLES AND QUALITY ASSURANCE

## 21. Required Deliverables

### German deliverables

- `Vegetable_Oxalates_German_Short.mp4`
- `narration_de.txt`
- `vegetable_oxalates_de.srt`
- `thumbnail_de.png`
- `youtube_metadata_de.txt`
- German narration audio
- German language configuration

### Russian deliverables

- `Vegetable_Oxalates_Russian_Short.mp4`
- `narration_ru.txt`
- `vegetable_oxalates_ru.srt`
- `thumbnail_ru.png`
- `youtube_metadata_ru.txt`
- Russian narration audio
- Russian language configuration

### Shared deliverables

- Updated multilingual rendering code
- Updated README
- Scientific verification notes, if necessary
- Rendering and validation report

Save all new deliverables within the existing project:

`C:\Projects\Video\output\Vegetable_Oxalates_Shorts`

Follow the existing project's output directory conventions.

## 22. Preview and Quality Assurance

Before rendering the complete videos, generate representative preview frames for all seven scenes in both new languages.

Pay particular attention to:

- Scene 2: Four higher-oxalate vegetable cards
- Scene 3: Variable oxalate content
- Scene 4: Six lower-oxalate vegetable cards
- Scene 6: Medical guidance and information cards

### Scientific validation

- Vegetable classifications are supported by reliable sources.
- Both videos preserve the original scientific meaning.
- High-oxalate foods are not described as universally unhealthy.
- Numerical values are not invented or exaggerated.
- Raw and cooked measurements are not mixed misleadingly.
- Soluble and total oxalates are correctly distinguished.
- Cooking-related oxalate reduction is not exaggerated.
- Calcium and hydration guidance is balanced.
- Kidney stone information is appropriate.
- No unsupported medical claims are introduced.
- Scientific terminology is translated correctly.

### Vegetable identification validation

- All 14 featured vegetable cards are present.
- German vegetable names are accurate.
- Russian vegetable names are accurate.
- Every vegetable image matches its localized label.
- Swiss chard is correctly identified.
- Beet greens are distinguished from beetroot.
- Amaranth greens are correctly identified.
- Higher and lower oxalate categories are visually distinct.
- Variable-content vegetables are not misleadingly classified.

### Language validation

- German narration sounds natural.
- Russian narration sounds natural.
- German pronunciation is correct.
- Russian pronunciation and word stress are correct.
- German special characters render correctly.
- Russian Cyrillic characters render correctly.
- No Unicode replacement characters are present.
- No unintended English or Chinese text remains.
- Subtitles match the spoken narration.
- Terminology is consistent throughout each video.

### Visual validation

- Visual style matches the existing EN and ZH videos.
- Warm ivory and sage-green gradients are consistent.
- All seven scenes are present.
- Vegetable cards remain readable.
- Six-card comparison layouts fit the vertical canvas.
- Scientific animations remain understandable.
- Vegetable imagery looks natural.
- Long German and Russian text wraps correctly.
- No text is clipped or overlapping.
- Subtitles do not overlap vegetable labels.
- Important content remains within safe areas.
- Thumbnails are correctly localized.
- All media assets are properly licensed.

### Audio validation

- Narration is clear and intelligible.
- Narration pacing is natural.
- No audio clipping or distortion.
- Background music does not overpower narration.
- Scene transitions match narration timing.
- Vegetable card animations match spoken vegetable names.
- Subtitles are synchronized.

### Technical validation

Use FFprobe or an equivalent tool to verify:

- Resolution is 1080 × 1920.
- Frame rate is 30 fps.
- Aspect ratio is 9:16.
- Video codec is H.264.
- Audio codec is AAC.
- Target duration is approximately 90–110 seconds.
- Duration does not exceed 120 seconds.
- Both MP4 files contain valid video and audio streams.
- Both MP4 files decode and play correctly.
- No missing scenes or unintended black frames.
- All required deliverables exist.

### Regression validation

- Existing English video remains unchanged.
- Existing Chinese video remains unchanged.
- Existing EN and ZH deliverables are preserved.
- Existing language configurations remain functional.
- Shared assets remain available.
- Previous spinach project remains unchanged.
- No unnecessary dependencies have been introduced.

## 23. Final Execution Instructions

Complete the implementation in the following order.

### Phase 1 — Inspect

1. Inspect the existing Vegetable Oxalates project.
2. Identify the current rendering architecture.
3. Identify reusable vegetable imagery and animations.
4. Inspect existing language and TTS configurations.
5. Inspect the previous Spinach Oxalates multilingual implementation, if available.
6. Record existing EN and ZH video checksums.
7. Inspect the existing scientific reference document.

### Phase 2 — Localize

8. Add German and Russian language configurations.
9. Finalize German narration and on-screen text.
10. Finalize Russian narration and on-screen text.
11. Verify all vegetable translations.
12. Verify scientific terminology and accuracy.
13. Configure German and Russian fonts.
14. Configure native German and Russian voices.
15. Adapt vegetable card layouts for longer localized labels.

### Phase 3 — Generate

16. Generate German narration audio.
17. Generate Russian narration audio.
18. Measure actual narration durations.
19. Calculate language-specific scene timings.
20. Synchronize vegetable card animations.
21. Generate synchronized German subtitles.
22. Generate synchronized Russian subtitles.
23. Generate representative preview frames.
24. Correct typography, wrapping, and layout issues.

### Phase 4 — Render

25. Render the complete German video.
26. Render the complete Russian video.
27. Generate both localized thumbnails.
28. Generate both localized YouTube metadata files.

### Phase 5 — Validate

29. Perform scientific and language validation.
30. Verify all vegetable images and labels.
31. Perform visual and audio quality checks.
32. Validate both MP4 files using FFprobe.
33. Verify existing EN and ZH video checksums.
34. Update the README.
35. Produce the final execution report.

## 24. Final Execution Report

After completion, provide a concise report containing:

### Implementation summary

- Files created
- Files modified
- Shared assets reused
- Components reused from the Spinach Oxalates project, if applicable
- Rendering architecture changes
- TTS engine and selected voices
- Fonts used
- Vegetable card layout adjustments
- Narration adjustments
- Scientific verification notes

### Video validation results

For each new video, report:

- Language
- Full output path
- Filename
- Actual duration
- Resolution
- Frame rate
- Video codec
- Audio codec
- File size
- Subtitle validation status
- Audio validation status
- Visual validation status
- Vegetable identification validation status

### Final language coverage

| Language | Locale | Expected status               |
| -------- | ------ | ----------------------------- |
| English  | en-US  | Existing — preserved          |
| Chinese  | zh-CN  | Existing — preserved          |
| German   | de-DE  | Newly generated and validated |
| Russian  | ru-RU  | Newly generated and validated |

Report actual results rather than automatically marking every item as successful.

Document any blockers, unavailable dependencies, rendering errors, scientific uncertainties, or incomplete deliverables.

## 25. Final Mandatory Requirements

- Do not stop after creating narration scripts.
- Do not stop after generating audio or preview frames.
- Render both complete videos if the required tools are available.
- Do not regenerate the completed English and Chinese videos.
- Do not unnecessarily replace the existing working architecture.
- Do not modify the previous Spinach Oxalates project.
- Do not claim completion unless both new MP4 files have been generated and validated.
- If rendering fails, identify the cause and attempt an appropriate correction before reporting failure.

**Final goal: Extend the existing Vegetable Oxalates project into a consistent four-language educational video collection — EN, ZH, DE, and RU — by producing two beautiful, scientifically reliable, naturally narrated German and Russian YouTube Shorts while preserving the completed English and Chinese versions.**

**The most important educational message must remain consistent across all four languages: High oxalate does not mean unhealthy. Variety, balance, appropriate portions, and individual dietary needs are what matter.**

## **Expected final video collection**

**🇺🇸 English — EN**

Vegetable_Oxalates_English_Short.mp4

**🇨🇳 Chinese — ZH**

Vegetable_Oxalates_Chinese_Short.mp4

**🇩🇪 German — DE**

Vegetable_Oxalates_German_Short.mp4

To generate

**🇷🇺 Russian — RU**

Vegetable_Oxalates_Russian_Short.mp4

To generate

## **Improvements specific to this project**

In addition to the safeguards from the previous Spinach Oxalates prompt, I've included:

- **Cross-project reuse:** Codex can reuse the German and Russian voices, fonts, and localization components from the previous spinach project, if available.
- **Vegetable translation reference:** Consistent German and Russian terminology for all 14 featured vegetables and eight additional research candidates.
- **Vegetable card synchronization:** Each vegetable card appears or becomes highlighted when the narrator mentions its name.
- **Adaptive comparison layouts:** Special attention to the six-card comparison scene, where longer German and Russian names could cause layout problems.
- **Series consistency:** Matching narration voices, typography, colors, animations, and presentation across both nutrition education projects.

You only need to give Codex this additional prompt. There is no need to resubmit the original EN/ZH prompt.

I have reviewed the attached original prompt but have not directly inspected your local Windows project, completed videos, or scientific reference files. The proposed rendering commands and directory structure are therefore illustrative, and Codex is instructed to adapt them to the existing implementation and verify the scientific content before rendering.

