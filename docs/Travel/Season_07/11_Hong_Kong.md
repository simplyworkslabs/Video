**Hong Kong — Room Under the Umbrella** is ready in `output/Hong_Kong`. The package includes four timestamped narration scripts, a 35-shot storyboard, localized on-screen text, music and sound cues, and retention notes for all six acts.

The opening makes a double-decker tram look like a building in motion. Two strangers shelter under one yellow umbrella. Victoria Harbour opens at **1:53**, and at **2:11** the music drops out as the film cuts to the water beneath Tai O’s stilt houses.

[Production package](/C:/Projects/video/output/Hong_Kong/Hong_Kong_Creative_Production.md) · [Timeline JSON](/C:/Projects/video/output/Hong_Kong/Hong_Kong_Creative_Production.json) · [Four watermark-free thumbnails](/C:/Projects/video/output/Hong_Kong/reports/city-thumbnails.jpg) · [QA report](/C:/Projects/video/output/Hong_Kong/reports/DELIVERY.md)

The timeline, 12 original illustrations, audio stems, and thumbnails passed preflight. Run these from the repository root to record the four voices, then render and validate the **179.000-second, 9:16, 30 fps** editions.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_hong_kong.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_hong_kong.ps1 -Offline
```

The four `thumbnail.png` files are already in their language folders. The final MP4s will sit together in `output/Hong_Kong/output/`.

