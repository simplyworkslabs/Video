Saved **Sydney — A Place to Breathe** in `output/Sydney`. The package includes four timestamped narration scripts, a 36-shot storyboard, localized on-screen text, music and sound cues, and retention notes for all six sections.

- [Creative production package](/C:/Projects/video/output/Sydney/Sydney_Creative_Production.md) · [Machine-readable timeline](/C:/Projects/video/output/Sydney/Sydney_Creative_Production.json)
- [Four localized thumbnail previews](/C:/Projects/video/output/Sydney/reports/city-thumbnails.jpg) · [Delivery and QA report](/C:/Projects/video/output/Sydney/reports/DELIVERY.md)

The edit opens on a wave breaking across Bronte Ocean Pool. It holds the Opera House and Harbour Bridge apart until **1:52**, then cuts from the skyline into Wendy’s Secret Garden at **2:10**. The four watermark-free `thumbnail.png` files are already in their language folders under `output/Sydney/output/`.

Run these from the repository root to record the voices, then render and validate the four **179.000-second, 9:16, 30 fps** MP4s.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_sydney.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_sydney.ps1 -Offline
```

The timeline, assets, and thumbnails passed preflight. Narration recording, rendering, and full media validation are pending your run. The four final MP4s will land together in `output/Sydney/output/`.

