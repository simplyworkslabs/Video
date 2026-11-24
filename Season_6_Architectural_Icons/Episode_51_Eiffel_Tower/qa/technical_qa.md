# Technical QA

| Check | Verified picture-and-score preview |
| --- | --- |
| Container and duration | MP4. Container, video and stereo AAC each present 179.000 seconds from zero. |
| Picture | 1080 × 1920, square pixels, H.264/yuv420p, 9:16. |
| Rate and count | Constant 30 fps. FFprobe returned 5,370 frames with consistent packet timestamp spacing. |
| Decode | Pass. No reported decode errors or black intervals. |
| Motion and cuts | All 26 shot starts and additional 02:04–02:16 views inspected. Two interior frames per shot confirm motion. |
| End and peak | Encoded audio is −16.2 dBTP and the last quarter-second decodes to digital silence. |

These checks apply to the shared picture and preview. Per-language narration, true-peak checks on voice mixes, SRT synchronization and final MP4 validation await speech access. [FFprobe and decode report](picture_and_score_preview.json), [master QA](visual_master.json), [language status](language_qa.md).
