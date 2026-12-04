Seville — Between the Beats is ready to build in output/Seville. A flamenco heel strike opens the film. The full Plaza de España reveal lands at 1:53, then the score drops away at 2:11 as the film slips into María Luisa Park. Fountain water carries the final seconds.

- Complete production package (output/Seville/Seville_Creative_Production.md) with four timestamped scripts, 35 shots, localized on-screen text, music and sound cues, retention notes, and the thumbnail concept
- Machine-readable timeline (output/Seville/Seville_Creative_Production.json)
- Four watermark-free thumbnails (output/Seville/reports/city-thumbnails.jpg)
- Delivery QA (output/Seville/reports/DELIVERY.md)

Preflight passed at 179.000 seconds, 1080 × 1920, 30 fps. All 12 original illustrations and four localized thumbnail.png files are in place. Voice recording, rendering, and final media validation are pending your run.

From C:\Projects\video, run these in order.

powershell -NoProfile -ExecutionPolicy Bypass -File .\run_seville.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_seville.ps1 -Offline

The four MP4s will go together in output/Seville/output/.

