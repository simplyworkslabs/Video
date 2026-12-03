**Beijing — A Little Light Inside** is ready in `output/Beijing`. The production package includes four timestamped narration scripts, a 35-shot storyboard, localized on-screen text, music and sound cues, and retention notes for all six acts.

The short opens on a brass knock and a sliver of light. A stranger holds a courtyard gate for someone walking a bicycle. At **1:53**, that sliver of gold becomes the full Forbidden City panorama. At **2:11**, the music drops out on a quiet lane. The final shot returns to the courtyard door.

[Production package](/C:/Projects/video/output/Beijing/Beijing_Creative_Production.md) · [Timeline JSON](/C:/Projects/video/output/Beijing/Beijing_Creative_Production.json) · [Four watermark-free thumbnails](/C:/Projects/video/output/Beijing/reports/city-thumbnails.jpg) · [QA report](/C:/Projects/video/output/Beijing/reports/DELIVERY.md)

The timeline, original artwork, audio stems, and thumbnails passed preflight. Run these from the repository root to record the four voices, then render and validate the **179.000-second, 9:16, 30 fps** editions.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_beijing.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_beijing.ps1 -Offline
```

The final MP4s will sit together in `output/Beijing/output/`. The four localized `thumbnail.png` files are already in their language folders there.

