## Singapore titles

| Language | Title |
|---|---|
| English | Singapore — Where the Water Lands |
| Simplified Chinese | 新加坡｜水滴落下的地方 |
| German | Singapur — Wo das Wasser landet |
| Russian | Сингапур — Куда падает вода |

## Montréal production package

**Montréal — Still Warm** opens with a wood-fired bagel hitting the board. A shared half gives the film its human moment, the Mount Royal skyline opens at **1:53**, and the score drops out at **2:11** as the film moves to the Lachine Canal.

- [Complete production package](C:/Projects/video/output/Montreal/Montreal_Creative_Production.md) with four timestamped scripts, a 35-shot storyboard, localized on-screen text, music and sound cues, retention notes, and the thumbnail concept
- [Machine-readable timeline](C:/Projects/video/output/Montreal/Montreal_Creative_Production.json)
- [Four watermark-free thumbnails](C:/Projects/video/output/Montreal/reports/city-thumbnails.jpg)
- [Delivery QA](C:/Projects/video/output/Montreal/reports/DELIVERY.md) and [original illustration prompts and provenance](C:/Projects/video/output/Montreal/assets/provenance.json)

Timeline and asset preflight passed for **179.000 seconds, 1080 × 1920, 30 fps**. All 11 original illustrations and four localized `thumbnail.png` files are in place. Voice recording, rendering, and final media validation are pending your run.

From `C:\Projects\video`, run these in order.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_montreal.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_montreal.ps1 -Offline
```

The four MP4s will go together in `output/Montreal/output/`.

