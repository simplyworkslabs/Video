**Québec City — What the River Keeps** opens mid-descent on the Dufferin Terrace toboggan run. Two passengers share a view through fogged ferry glass before the full Château Frontenac skyline appears at **1:53**. At **2:11**, the score drops out and the film follows the St. Lawrence into a quiet winter dawn.

- [Complete production package](C:/Projects/video/output/Quebec_City/Quebec_City_Creative_Production.md) with four timestamped scripts, a 35-shot storyboard, localized on-screen text, sound cues, retention notes, and the thumbnail concept
- [Machine-readable timeline](C:/Projects/video/output/Quebec_City/Quebec_City_Creative_Production.json)
- [Four watermark-free city-name thumbnails](C:/Projects/video/output/Quebec_City/reports/city-thumbnails.jpg)
- [Delivery QA](C:/Projects/video/output/Quebec_City/reports/DELIVERY.md) and [original illustration prompts and provenance](C:/Projects/video/output/Quebec_City/assets/provenance.json)

Timeline and asset preflight passed at **179.000 seconds, 1080 × 1920, 30 fps**. All 10 original illustrations and four localized `thumbnail.png` files are in place. Voice recording, rendering, and final media validation are pending your run.

From `C:\Projects\video`, run these in order.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_quebec_city.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_quebec_city.ps1 -Offline
```

The four MP4s will go together in `output/Quebec_City/output/`.

