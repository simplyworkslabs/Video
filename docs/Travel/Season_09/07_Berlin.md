in output/Berlin folder, Read @Berlin_Codex_Production_Prompt.md and execute its instructions using @Berlin_Creative_Production.json as the machine-readable source of truth and @Berlin_Creative_Production.md as the editorial reference.

Reuse the successfully completed Budapest video production pipeline wherever possible.

Preserve the supplied Berlin creative narrative, multilingual scripts, cinematic storyboard, and exact 179-second timeline.

Produce all four localized video editions without modifying the completed Budapest production files.

---
---

All four **watermark-free illustrated Berlin Shorts** are complete. Each MP4 was verified at **179.000 seconds, 1080×1920, and 30 fps**, with the supplied narration and 48-shot timeline preserved.

- [English MP4](C:/Projects/video/output/Berlin/output/Berlin_Cinematic_Travel_Short_EN.mp4)
- [Simplified Chinese MP4](C:/Projects/video/output/Berlin/output/Berlin_Cinematic_Travel_Short_ZH.mp4)
- [German MP4](C:/Projects/video/output/Berlin/output/Berlin_Cinematic_Travel_Short_DE.mp4)
- [Russian MP4](C:/Projects/video/output/Berlin/output/Berlin_Cinematic_Travel_Short_RU.mp4)

The four files are together in `output/Berlin/output`. Budapest’s completed exports are unchanged. The [production package](C:/Projects/video/output/Berlin/README.md) includes subtitles, thumbnails, and publishing copy. The [QA report](C:/Projects/video/output/Berlin/reports/DELIVERY.md) records the completed technical checks and the pending independent historical, native-language, and commercial-rights reviews.

To rebuild from the cached narration, run this from the repository root:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_berlin.ps1 -Offline
```

