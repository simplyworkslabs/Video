Seoul — Room for One More is ready in output/Seoul. The package includes four timestamped narration scripts, a 35-shot storyboard, localized on-screen text, music and sound cues, retention notes for all six acts, and four watermark-free thumbnails.

The opening turns a palace upside down in its own reflection. At Gwangjang Market, a vendor slides out a stool for someone caught in the rain. The full Namsan skyline opens at 1:53, then the music drops out at 2:11 as the film cuts to one footstep along the Naksan wall.

Production package (/C:/Projects/video/output/Seoul/Seoul_Creative_Production.md) · Timeline JSON (/C:/Projects/video/output/Seoul/Seoul_Creative_Production.json) · Thumbnail previews (/C:/Projects/video/output/Seoul/reports/city-thumbnails.jpg) · QA report (/C:/Projects/video/output/Seoul/reports/DELIVERY.md)

The timeline, 11 original illustrations, audio stems, and thumbnails passed preflight. Run these from the repository root to record the voices, then render and validate the four 179.000-second, 9:16, 30 fps editions.

powershell -NoProfile -ExecutionPolicy Bypass -File .\run_seoul.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_seoul.ps1 -Offline

The thumbnails are already in their language folders. The final MP4s will sit together in output/Seoul/output/.

