in output/Budapest folder, Read @Codex_Production_Prompt.md and execute its instructions using @Budapest_Creative_Production.json as the machine-readable source of truth and @Budapest_Creative_Production.md as the editorial reference.

Inspect the existing project first, preserve the supplied creative narrative and multilingual scripts, and proceed with the complete production workflow for all four language editions.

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

