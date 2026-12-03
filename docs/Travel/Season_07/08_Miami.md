| Language | Sydney | Miami |
|---|---|---|
| English | Sydney — A Place to Breathe | Miami — Where the Water Goes Quiet |
| Simplified Chinese | 悉尼｜给自己一口喘息的空间 | 迈阿密｜水声渐静的地方 |
| German | Sydney — Ein Ort zum Durchatmen | Miami — Wo das Wasser leise wird |
| Russian | Сидней — Место, где можно выдохнуть | Майами — Там, где стихает вода |

The [Miami production package](/C:/Projects/video/output/Miami/Miami_Creative_Production.md) is saved in `output/Miami`. The 35-shot timeline, four localized scripts, original artwork, audio stems, and [watermark-free thumbnails](/C:/Projects/video/output/Miami/reports/city-thumbnails.jpg) passed preflight.

Run these from the repository root to record the voices, then render and validate the four MP4s.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_miami.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_miami.ps1 -Offline
```

