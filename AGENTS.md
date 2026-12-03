# Episode production

Keep every video export watermark-free, including previews.

Create new episode project folders under `output/`. Keep PowerShell launchers at the repository root.

Use recognizable names for export and preview folders, such as a language or a numbered revision. Keep final MP4s together in the episode's output folder. Use hashes for internal cache keys and verification records.

For each localized YouTube Short, create a watermark-free 1080 × 1920 `thumbnail.png` with the city name clearly visible in the edition's language. Save it under the episode's `output/English`, `output/German`, `output/Simplified-Chinese`, or `output/Russian` folder for the corresponding MP4.

For each episode, generate the original image plates with the built-in image tool and save them with provenance in the episode folder. Provide a ready-to-run PowerShell launcher and the exact commands to run from the repository root. Leave voice recording, rendering, and full media validation for the user to run unless they explicitly ask you to run them. Use the established offline workflow when inputs are cached.

Use free Edge TTS as the only narration service. Use the established original-image asset workflow or a free local generator for visuals. Do not add, research, or depend on paid services or paid API credentials.

The launcher should build the localized MP4s and validate the episode's technical contract. Record historical, native-language, and commercial rights review status separately in QA. A reviewer approval file or manual sign-off is optional for technical exports. Preserve previous exports and published videos. Record completed checks and unresolved reviews accurately in the delivery report.
