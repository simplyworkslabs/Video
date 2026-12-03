**Toronto titles**

- **English** · Toronto — A Little Warmth in the Rain
- **Simplified Chinese** · 多伦多｜雨里的一点暖意
- **German** · Toronto — Ein bisschen Wärme im Regen
- **Russian** · Торонто — Немного тепла под дождём

The [production package](/C:/Projects/video/output/Toronto/Toronto_Creative_Production.md) is ready in `output/Toronto`. It includes four timed scripts, a 35-shot storyboard, localized on-screen text, sound design, and retention notes. A red streetcar opens the film, the full skyline arrives at **1:53**, and the music drops away on Ward’s Island at **2:11**.

The [timeline](/C:/Projects/video/output/Toronto/Toronto_Creative_Production.json), 12 original illustrations, audio stems, and [four watermark-free thumbnails](/C:/Projects/video/output/Toronto/reports/city-thumbnails.jpg) passed preflight. Run these from the repository root to record the voices, then render and validate the four **179.000-second, 9:16, 30 fps** MP4s.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_toronto.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_toronto.ps1 -Offline
```

The thumbnails are already in their language folders. The final MP4s will sit together in `output/Toronto/output/`.

