in output/London folder, Read @London_Codex_Production_Prompt.md and execute its instructions using @London_Creative_Production.json as the machine-readable source of truth and @London_Creative_Production.md as the editorial reference.

Reuse the existing Budapest or Berlin production pipeline wherever possible.

Preserve the supplied London creative narrative, multilingual scripts, cinematic storyboard, and exact 179-second timeline.

Produce all four localized video editions without modifying previous destination production files.

---
---

All four watermark-free editions of **London — The City Between Seconds** are ready in `output/London/output`. Each preserves the supplied narration and 48-shot edit and was verified at **179.000 seconds, 1080×1920, and 30 fps**.

- [English MP4 · British narration](C:/Projects/video/output/London/output/London_Cinematic_Travel_Short_EN.mp4)
- [Simplified Chinese MP4](C:/Projects/video/output/London/output/London_Cinematic_Travel_Short_ZH.mp4)
- [German MP4](C:/Projects/video/output/London/output/London_Cinematic_Travel_Short_DE.mp4)
- [Russian MP4](C:/Projects/video/output/London/output/London_Cinematic_Travel_Short_RU.mp4)

The videos use the series’ illustrated format, with original generated imagery and synthesized sound. The [production package](C:/Projects/video/output/London/README.md) includes captions, thumbnails, and publishing copy. The [QA report](C:/Projects/video/output/London/reports/DELIVERY.md) records the completed technical checks and the pending independent historical, native-language, and commercial rights reviews. Previous destination files were left untouched.

To rebuild from cached narration, run from the repository root:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_london.ps1 -Offline
```

