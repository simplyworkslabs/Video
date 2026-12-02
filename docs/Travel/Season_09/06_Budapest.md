in output/Budapest folder, Read @Codex_Production_Prompt.md and execute its instructions using @Budapest_Creative_Production.json as the machine-readable source of truth and @Budapest_Creative_Production.md as the editorial reference.

Inspect the existing project first, preserve the supplied creative narrative and multilingual scripts, and proceed with the complete production workflow for all four language editions.

---
---

The **Budapest Creative Production Package** is complete, including the actual narrative scripts in all four languages and the separate Codex execution prompt.

## **1. Download production files**

**Budapest_Creative_Production.json**

Machine-readable creative package · 57 KB

Download JSON⁠

**Budapest_Creative_Production.md**

Complete creative scripts for your editorial review

Download Markdown⁠

**Codex_Production_Prompt.md**

Technical implementation and rendering instructions

Download Codex Prompt⁠

## **2. Creative concept**

[Hungarian Parliament](https://images.openai.com/static-rsc-4/-BGeyYA2jYqX32-13Hk91QpJCT2f9pi8nJZ0HlWrm6FXaU1YbPtNnlDasRRPc36mjpVfoIy16pZKnzpa_IS_RkLK5wkz_N6nQohPj75c7aHgFoGHZdG_YMoXMq6hyeD12pHiwkDP8RG51DbN_1MCf7xMBhy2IYgfMsTa3vse818TSVhggUYmwpfx-69-heIw?purpose=inline)

[Imperial Capitals: Prague, Vienna & Budapest | Bestway Tours & Safaris](https://images.openai.com/static-rsc-4/j1mQ9ryTlFIzZ_1Q2oaEDOit_2fpEYXEvpEK-8QRuiSOiVOrNqzZt5nDHPd2RmD86ai_ukEQhvPwIoluqLBjMZytF1J_KHEw8Sd8DhqTNfQdyUtg4liIQW2E9Y1Bql6y_aoau-rpkFFTEh7ePvoYdBXUatBFAtKx95YPzLxiGw4?purpose=inline)

[Budapest Donau river waterfront historic yellow tramway view](https://images.openai.com/static-rsc-4/y9W26ujecbe17hDlWinulaYVZ2BLycI9P4nshpFRTKLGSX5j6s24SilXSb2mCV2jfAhWBoIlVwpWfa9b9ftSEJxI5jdDROfAKp3A8cXRpfNADOKlAmZ8RzfmAeLv8gD8uuoe5095w6hO6dwNfHZKvHxwcxQa-tvITmqORCw2Arrmza0P3NGFcs1n4xXnCbuC?purpose=inline)

10

# **Budapest — Two Banks, One Soul**

Cinematic Travel Series

The central narrative explores the contrast between Budapest's magnificent architecture and the intimate rhythms of everyday life, with the Danube connecting the entire story.

I refined the original title from *Two Cities, One Soul* to *Two Banks, One Soul* because modern Budapest was formed by the union of Buda, Pest and Óbuda in 1873.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://www.budapesthungary.hu\&sz=32)

budapesthungary.hu+1



**Opening narration:**

> What if a river could dream?

**Closing narration:**

> Some places stay in your photographs. Budapest stays somewhere deeper. Save this moment for the day you find yourself here.

The final visual returns to the opening river reflection, creating a natural connection for replay.

## **3. Production package overview**

Exact timeline duration

# **179.000s**

Cinematic shots

# **48**

Multilingual narration segments

# **68**

17 per language

Frames per video

# **5,370**

| Included content               | Status    |
| ------------------------------ | --------- |
| Original creative narrative    | Complete  |
| English narration              | Complete  |
| Simplified Chinese narration   | Complete  |
| German narration               | Complete  |
| Russian narration              | Complete  |
| Shot-by-shot storyboard        | Complete  |
| Frame-accurate visual timeline | Validated |
| Localized on-screen text       | Complete  |
| Music and sound direction      | Complete  |
| Retention strategy             | Complete  |
| Thumbnail concept              | Complete  |
| Localized YouTube metadata     | Complete  |
| Codex execution prompt         | Complete  |

## **4. How to give the files to Codex**

Download all three files into the same project folder:

```
Budapest/
├── Budapest_Creative_Production.json
├── Budapest_Creative_Production.md
└── Codex_Production_Prompt.md
```

Then give Codex this short instruction:

Read @Codex_Production_Prompt.md and execute its instructions using @Budapest_Creative_Production.json as the machine-readable source of truth and @Budapest_Creative_Production.md as the editorial reference.

Inspect the existing project first, preserve the supplied creative narrative and multilingual scripts, and proceed with the complete production workflow for all four language editions.

You do **not** need to give Codex the earlier lengthy prompt. The new downloadable prompt replaces it.

## **5. Final output expected from Codex**

| Video                   | Duration | Resolution  |
| ----------------------- | -------- | ----------- |
| 🇺🇸 English            | 179s     | 1080 × 1920 |
| 🇨🇳 Simplified Chinese | 179s     | 1080 × 1920 |
| 🇩🇪 German             | 179s     | 1080 × 1920 |
| 🇷🇺 Russian            | 179s     | 1080 × 1920 |

All four videos will use the same master visual timeline at 30 fps.

**Production note:** The visual timeline has been programmatically validated. Actual voiceover durations, native-speaker review, media acquisition, licensing, subtitle synchronization and final rendering remain part of Codex's production workflow. The narration timestamps are editorial targets until the generated audio is measured.

This three-file structure can also serve as our standard for future cinematic travel destination Shorts.

---
---

**Budapest — Two Banks, One Soul** now has recorded narration, measured SRT and VTT captions, preview audio mixes, publishing metadata, and authentic Parliament thumbnails for all four editions. The supplied story, scripts, shot order, and timing were preserved.

The shared watermarked picture preview passed a full decode at **179.000 seconds and 5,370 frames**. All four localized openings were also checked with their recorded narration and first-frame titles. [Timed picture preview](/C:/Projects/video/output/Budapest/previews/ILLUSTRATIVE_PREVIEW_Budapest_SHARED_PICTURE.mp4) · [Localized opening checks](/C:/Projects/video/output/Budapest/reports/opening-samples.json)

**The four final documentary MP4s are blocked.** The brief requires authentic media, and 48 footage slots and 35 location-audio slots still need verified sources. The 26 generated plates are for watermarked review. Independent historical, native-language, and commercial-rights reviews remain open. [Acquisition list](/C:/Projects/video/output/Budapest/production/acquisition.csv) · [Delivery and QA report](/C:/Projects/video/output/Budapest/reports/DELIVERY.md)

Once the cleared media is registered, run from `C:\Projects\video` to build and validate all four editions using the cached narration:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_budapest.ps1 -Offline
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_budapest.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_budapest.ps1 -Offline
```

