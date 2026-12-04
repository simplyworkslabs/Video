**Singapore — Where the Water Lands** opens inside the spray of an indoor waterfall. A shared table at Maxwell gives the film its human moment. The Supertrees fill the frame at **1:53**, then the score drops out at **2:11** as the film moves to a quiet mangrove boardwalk.

- [Complete production package](C:/Projects/video/output/Singapore/Singapore_Creative_Production.md) with four timestamped scripts, a 35-shot storyboard, localized on-screen text, sound cues, retention notes, and the thumbnail concept
- [Machine-readable timeline](C:/Projects/video/output/Singapore/Singapore_Creative_Production.json)
- [Four watermark-free city-name thumbnails](C:/Projects/video/output/Singapore/reports/city-thumbnails.jpg)
- [Delivery QA](C:/Projects/video/output/Singapore/reports/DELIVERY.md) and [original illustration prompts and provenance](C:/Projects/video/output/Singapore/assets/provenance.json)

The timeline and assets passed preflight at **179.000 seconds, 1080 × 1920, 30 fps**. The 10 original illustrations and four localized `thumbnail.png` files are in place. Voice recording, rendering, and final media validation are pending your run.

From `C:\Projects\video`, run these in order.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_singapore.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_singapore.ps1 -Offline
```

The four MP4s will go together in `output/Singapore/output/`.

