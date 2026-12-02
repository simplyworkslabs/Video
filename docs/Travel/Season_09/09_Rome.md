in output/Rome folder, Read @Rome_Codex_Production_Prompt.md and execute its instructions using @Rome_Creative_Production.json as the machine-readable source of truth and @Rome_Creative_Production.md as the editorial reference.

Reuse the existing successful Budapest, Berlin, or London production pipeline wherever possible.

Preserve the supplied Rome creative narrative, multilingual scripts, cinematic storyboard, and exact 179-second timeline.

Produce all four localized video editions without modifying previous destination production files.

---
---

All four watermark-free editions of **Rome — The Past Is Still Alive** are ready in `output/Rome/output`. Each preserves the supplied narration and 48-shot edit and was verified at **179.000 seconds, 1080×1920, and 30 fps**.

- [English MP4](C:/Projects/video/output/Rome/output/Rome_Cinematic_Travel_Short_EN.mp4)
- [Simplified Chinese MP4](C:/Projects/video/output/Rome/output/Rome_Cinematic_Travel_Short_ZH.mp4)
- [German MP4](C:/Projects/video/output/Rome/output/Rome_Cinematic_Travel_Short_DE.mp4)
- [Russian MP4](C:/Projects/video/output/Rome/output/Rome_Cinematic_Travel_Short_RU.mp4)

The videos use the series’ illustrated format, with 27 original generated plates and synthesized sound. The covers use a credited Pantheon photograph. The [production package](C:/Projects/video/output/Rome/README.md) includes captions, thumbnails, and publishing copy. The [QA report](C:/Projects/video/output/Rome/reports/DELIVERY.md) records the completed technical checks and the open independent historical, native-language, and commercial rights reviews. Previous destination files were left untouched.

To rebuild from cached narration, run from the repository root:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_rome.ps1 -Offline
```

