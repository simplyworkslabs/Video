**Los Angeles — A Seat by the Water** is ready in `output/Los_Angeles`. The package includes all four timestamped narration scripts, a 35-shot storyboard, localized on-screen text, music and sound cues, and retention notes for each act.

The Short opens on an orange railcar that seems to hang above the street. A seat saved for a friend gives the film its emotional through-line. The full city reveal lands at **1:53**, the score cuts to pond sound at **2:11**, and the final shot holds on an empty bench.

[Production package](/C:/Projects/video/output/Los_Angeles/Los_Angeles_Creative_Production.md) · [Timeline JSON](/C:/Projects/video/output/Los_Angeles/Los_Angeles_Creative_Production.json) · [Four watermark-free thumbnails](/C:/Projects/video/output/Los_Angeles/reports/city-thumbnails.jpg) · [QA report](/C:/Projects/video/output/Los_Angeles/reports/DELIVERY.md)

Run these from the repository root to record the four voices, then render and validate the **179.000-second, 9:16, 30 fps** editions.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_los_angeles.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_los_angeles.ps1 -Offline
```

The timeline, original artwork, local audio stems, and thumbnails passed preflight. The thumbnails are already in their language folders. The four final MP4s will go together in `output/Los_Angeles/output/` after your run.

