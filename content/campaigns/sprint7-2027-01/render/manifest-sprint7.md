# Manifest — sprint7 video renders (Day 1, 2027-01-01)

Proof-of-production document. This file records renders ONLY — no publish entries. A video is published only when publish-log.md gains a live URL.

## Files (all verified with ffprobe)

| File | Codec | Size | Duration | Frames | Notes |
|---|---|---|---|---|---|
| render/video-v1-sprint7-1080x1920.mp4 | H.264 yuv420p | 4,980,011 B | 33.000s | 990 | 1080×1920 @30fps, "Stop paying $48/month" → aiguides |
| render/video-v2-sprint7-1080x1920.mp4 | H.264 yuv420p | 4,480,693 B | 33.000s | 990 | "I lost a $600 client" → ffkit |
| render/video-v3-sprint7-1080x1920.mp4 | H.264 yuv420p | 4,472,184 B | 33.000s | 990 | "2 minutes to look professional" → canva |
| render/video-v4-sprint7-1080x1920.mp4 | H.264 yuv420p | 4,336,814 B | 33.000s | 990 | "One-page production table" → svc |
| render/video-v5-sprint7-1080x1920.mp4 | H.264 yuv420p | 4,737,626 B | 33.000s | 990 | "Home office under $15" → office/affiliate, disclosure scene on-screen |
| render/cover-v1..v5.png | PNG | — | — | — | Static covers (title + kicker + brand mark) |

Scene timeline (all videos): 3s hook (amber underline) → 8s problem (red chip) → 11s fix (green chip) → 6s result (checklist) → 5s CTA; v5 CTA carries the mandatory "Affiliate links disclosed in description" pill.

## Visual checks performed

- v1/scene1.png read: title, underline, card, subtitle panel, brand mark all legible.
- v5/scene5.png read: CTA + amber disclosure pill legible (compliance scene verified).
- Final v4 frame at 13s extracted and read: chip, title, 4-row table mock, subtitle correct.
- No voiceover track: TTS English voice not available in the connected tool; on-screen text carries the full message; manual VO recording remains optional for the user before upload.

## Production stack

Python PIL (DejaVu Sans, LTR layout) → scenes; FFmpeg zoompan + fade + concat (libx264, crf 20) → final MP4. Scripts: `scripts/render_sprint7.py` + `scripts/assemble_sprint7.sh`.

## Publish state (honest)

NONE of the 5 videos is published. Ready upload packs with captions and per-platform UTM: 03-platform-content.md. TikTok/YouTube upload is manual (no publish API connected). No publish-log.md entry may be written before a live URL exists.
