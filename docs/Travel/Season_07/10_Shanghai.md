**Shanghai — Follow the Smallest Light** is ready in `output/Shanghai`. The production package includes four timestamped narration scripts, a 35-shot storyboard, localized on-screen text, music and sound cues, and retention notes for all six sections.

A ferry wake splits the city’s reflection in the first frame. A warm breakfast bag passed to a rain-soaked courier brings the story down to street level. The full Pudong skyline arrives at **1:53**. At **2:11**, the score drops away, leaving one lit window and a leaf scraping the curb.

[Production package](/C:/Projects/video/output/Shanghai/Shanghai_Creative_Production.md) · [Timeline JSON](/C:/Projects/video/output/Shanghai/Shanghai_Creative_Production.json) · [Four watermark-free thumbnails](/C:/Projects/video/output/Shanghai/reports/city-thumbnails.jpg) · [QA report](/C:/Projects/video/output/Shanghai/reports/DELIVERY.md)

The timeline, original illustrations, audio stems, and thumbnails passed preflight. Run these from the repository root to record the four voices, then render and validate the **179.000-second, 9:16, 30 fps** editions.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_shanghai.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_shanghai.ps1 -Offline
```

The four `thumbnail.png` files are already in their language folders. The final MP4s will sit together in `output/Shanghai/output/`.

