**Vancouver — The Water Has Time** is ready in `output/Vancouver`. The package includes four timestamped narration scripts, a 35-shot storyboard, localized on-screen text, sound design, retention notes for all six acts, and four watermark-free thumbnails.

A floatplane hits the water in the opening frame. Later, a stranger returns a dropped red mitten on the seawall. The full harbour opens at **1:53**. At **2:11**, the music drops out as the film cuts to a ripple in Lost Lagoon.

[Production package](/C:/Projects/video/output/Vancouver/Vancouver_Creative_Production.md) · [Timeline JSON](/C:/Projects/video/output/Vancouver/Vancouver_Creative_Production.json) · [Thumbnail previews](/C:/Projects/video/output/Vancouver/reports/city-thumbnails.jpg) · [QA report](/C:/Projects/video/output/Vancouver/reports/DELIVERY.md)

The **179.000-second, 9:16, 30 fps** timeline, 11 original illustrations, audio stems, and thumbnails passed preflight. Run these from the repository root to record the voices, then render and validate the four editions.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_vancouver.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_vancouver.ps1 -Offline
```

The thumbnails are already in their language folders. The final MP4s will sit together in `output/Vancouver/output/`.

