**Vienna Is Upside Down** is ready to build. The 179-second Short opens on an inverted Prater wheel. One red cabin light carries the story through rain-slick tram tracks and the opera’s standing room, then pays off in a skyline reveal at **2:04**. The film ends on the same light.

From `C:\Projects\video`, run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_vienna.ps1
```

The launcher records narration with Edge TTS, renders and validates the four localized MP4s, and saves them under `Vienna\exports\`. Add `-Language en` for English only. To record narration first and render from the cache afterward, run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_vienna.ps1 -VoicesOnly
powershell -NoProfile -ExecutionPolicy Bypass -File .\run_vienna.ps1 -Offline
```

- [Production package](/C:/Projects/video/Vienna/PRODUCTION.md) — exact spoken timestamps, 22-shot direction, on-screen text, sound design, retention notes, and thumbnail concept.
- [Thumbnail](/C:/Projects/video/Vienna/thumbnail.png) · [Eight original image plates and provenance](/C:/Projects/video/Vienna/assets/provenance.json) · [QA and delivery status](/C:/Projects/video/Vienna/QA.md)

The timeline and asset checks passed, along with a three-second local encode. Edge TTS and the full renders are left for your run. Independent historical and visual accuracy, native-language, and commercial-rights reviews remain open.

