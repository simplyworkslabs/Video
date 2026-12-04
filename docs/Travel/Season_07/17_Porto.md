## Seville titles

| Language | Title |
|---|---|
| English | Seville — Between the Beats |
| Simplified Chinese | 塞维利亚｜两拍之间 |
| German | Sevilla — Zwischen den Schlägen |
| Russian | Севилья — Между ударами |

## Porto production package

**Porto — A Light Left On** opens with a metro headlight cutting through mist. The full Douro crossing lands at **1:53**. At **2:11**, the score drops away into a quiet Miragaia lane, where the light that crossed the river returns as a reflection on a doorstep.

- [Complete production package](C:/Projects/video/output/Porto/Porto_Creative_Production.md) with four timestamped scripts, a 35-shot storyboard, localized on-screen text, sound cues, retention notes, and the thumbnail concept
- [Machine-readable timeline](C:/Projects/video/output/Porto/Porto_Creative_Production.json)
- [Four watermark-free city-name thumbnails](C:/Projects/video/output/Porto/reports/city-thumbnails.jpg)
- [Delivery QA](C:/Projects/video/output/Porto/reports/DELIVERY.md)

Preflight passed at **179.000 seconds, 1080 × 1920, 30 fps**. All 11 original illustrations and four localized `thumbnail.png` files are in place. Voice recording, rendering, and final media validation are pending your run.

From `C:\Projects\video`, run these in order.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_porto.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_porto.ps1 -Offline
```

The four MP4s will go together in `output/Porto/output/`.

