**Taipei — A Seat for You** opens inside a wok flare. A cook sets out a red stool, Taipei 101 fills the frame at **1:53**, and the score drops away at **2:11**. The film ends on a single gold reflection in the Tamsui River.

- [Complete production package](C:/Projects/video/output/Taipei/Taipei_Creative_Production.md) with four timestamped scripts, a 35-shot storyboard, localized on-screen text, music and sound cues, retention notes, and the thumbnail concept
- [Machine-readable timeline](C:/Projects/video/output/Taipei/Taipei_Creative_Production.json)
- [Four watermark-free city-name thumbnails](C:/Projects/video/output/Taipei/reports/city-thumbnails.jpg)
- [Delivery QA](C:/Projects/video/output/Taipei/reports/DELIVERY.md)

Preflight passed at **179.000 seconds, 1080 × 1920, 30 fps**. All 10 original illustrations and four localized `thumbnail.png` files are in place. Voice recording, rendering, and final media validation are pending your run.

Run these in order from `C:\Projects\video`.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_taipei.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_taipei.ps1 -Offline
```

The four MP4s will go together in `output/Taipei/output/`.

I also fixed a stale variable in Porto’s final QA script that would have stopped it while writing the delivery report.

