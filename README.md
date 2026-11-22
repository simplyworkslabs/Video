# Stock Loss Recovery — YouTube Short

This project renders a complete 90-second, 1080×1920 financial-literacy Short showing why a 20% decline followed by a 20% gain leaves an investment down 4%.

## Deliverables

- `Stock_Loss_Recovery_Explained_YouTube_Short.mp4` — H.264/AAC video with burned-in captions
- `thumbnail.png` — 1080×1920 vertical thumbnail
- `narration_script.txt` — final scene-numbered narration
- `subtitles.srt` — synchronized English captions
- `youtube_metadata.txt` — title, description, hashtags, and pinned comment
- `config.json`, `generate_video.py` — editable source

## Requirements

- Windows 10/11 with Segoe UI fonts
- Python 3.10+
- FFmpeg and FFprobe on `PATH`, including `libx264`, `libass`, `libfreetype`, and `flite`

No Python packages, external APIs, credentials, stock footage, or downloaded music are required. The subtle music bed is generated mathematically and is royalty-free by construction.

## Render and validate

```powershell
python generate_video.py
python validate_outputs.py
```

For a faster rerun that reuses previously rendered scene files:

```powershell
$env:VIDEO_USE_CACHE='1'
python generate_video.py
```

Delete `build/` or omit `VIDEO_USE_CACHE` after changing scene graphics.

## Change the project

- Edit narration in `narration_script.txt`.
- Edit caption wording and timing in `subtitles.srt`.
- Edit scene lengths, colors, FPS, and offline voice in `config.json`.
- Edit layouts, animation reveals, bar charts, and typography in `scene_filters()` inside `generate_video.py`.

## Light and dark themes

Both palettes are centralized in `config.json` under `themes.light` and `themes.dark`. The light theme uses a warm-ivory to soft-blue gradient, deep-slate typography, white cards, and muted financial colors. The original dark theme remains available without duplicating the scene logic.

Generate the four visual checkpoints first:

```powershell
python render_light_theme.py --previews-only
```

After reviewing them, render the separate light-theme deliverable:

```powershell
$env:VIDEO_USE_CACHE='1'
python render_light_theme.py
```

This produces `Stock_Loss_Recovery_Explained_Light_Theme.mp4` and preserves `Stock_Loss_Recovery_Explained_YouTube_Short.mp4`. The light render copies the original audio track without re-synthesizing or re-encoding it.

The configured renderer uses Microsoft Edge's online neural speech service through `edge-tts`, with the friendly American `en-US-AvaNeural` voice. It needs internet access while generating narration but does not require an API key.

Install it once, then rebuild only the voice and final encode:

```powershell
powershell -ExecutionPolicy Bypass -File install_neural_voice.ps1
powershell -ExecutionPolicy Bypass -File rebuild_with_neural_voice.ps1
```

Change `edge_voice` or `edge_rate` in `config.json` to adjust the narrator. To list currently available voices after installation, run `.venv\Scripts\edge-tts.exe --list-voices`.

## Math and quality checks

The build asserts `100 × 0.8 × 1.2 = 96`, a net return of `-4%`, and the recovery gains for 10%, 20%, 30%, 50%, and 80% losses. `validate_outputs.py` checks resolution, duration, H.264 video, AAC audio, and the thumbnail.

All charts use a zero baseline. The closing disclaimer states: “For educational purposes only. Not financial advice.”
