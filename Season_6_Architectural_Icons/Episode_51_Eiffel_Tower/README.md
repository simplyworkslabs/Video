# Episode 51 — Eiffel Tower

**The Iron Giant That Changed Paris**  
**埃菲尔铁塔：改变巴黎天际线的钢铁巨人**

Season 6 opens with a 26-shot edit. The first full view appears at 00:18. From 02:04 to 02:16 the film looks up through the ironwork and opens out across Paris. The last view is a silhouette in natural blue hour.

## Production package

- [Season 6 production standard](../SEASON_6_PRODUCTION_STANDARD.md), [26-shot storyboard](scripts/storyboard.json) and [six scripts](scripts/).
- [Historical fact check](research/fact_check.md), [source register](research/source_register.md) and [lighting rights](research/image_rights_review.md).
- [Architectural reference sheet](visuals/architectural_reference/README.md), [generation manifest](manifests/ai_generation_manifest.json) and [asset rights](manifests/commercial_use.md).
- [Localized thumbnails](thumbnails/), [publishing packages](metadata/) and [QA](qa/).
- [Picture-and-score preview](previews/Episode_51_Eiffel_Tower_Picture_and_Score.mp4), [clean picture master](visuals/visual_master/picture_179.mp4) and [technical validation](qa/technical_qa.md).

The preview is 179.000 seconds with 5,370 frames at constant 30 fps. It passes full decode and has a quiet audio tail. The 02:10 crop keeps the complete modern antenna in frame. Camera motion is produced from the original stills. Neural image-to-video was unavailable in this session.

## Render

Run the launcher from `C:\Projects\video` in a PowerShell session that can reach the configured speech service.

```powershell
powershell -ExecutionPolicy Bypass -File .\run_episode_51.ps1
```

Use `-Language ru` or another locale code to resume that locale. `-VoicesOnly` measures real narration and builds synchronized UTF-8 SRTs. `-VisualsOnly` builds picture, sound and covers. `-Offline` uses valid existing speech caches. The runner reuses successful takes and verifies each release before assigning its final filename.

All six requests were denied at `speech.platform.bing.com:443` before recording began. Narration, synchronized subtitles, localized mixes and the six narrated final MP4s remain pending. The actual motion method and visual review are recorded in the picture QA.
