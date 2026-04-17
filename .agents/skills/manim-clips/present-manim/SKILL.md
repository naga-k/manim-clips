---
name: present-manim
description: >
  Board and Google Slides management for a Manim video series. Use this skill
  whenever the user wants to update the video board, add or remove a video from
  the presentation, re-upload renders to Drive, regenerate the HTML preview, or
  update the shared Google Slides deck. Also use it when the user says "update
  the slides", "push to Drive", "regenerate the board", or "add video N to the
  deck".
---

# present-manim — Manim Series Board & Slides

Manages the dual-output board generator for a Manim video series: an HTML
preview board and a shared Google Slides deck backed by Drive video embeds.

## Expected project structure

```
<board_script>.py           # VIDEOS list + --mode local|slides generator
media/output/board.html     # HTML board output
.drive_video_ids.json       # Drive file ID cache (prevents re-uploads)
.slides_presentation_id.json  # Cached presentation ID (stable URL across runs)
client_secret_*.json        # OAuth2 credentials (gitignored)
.google_token.json          # Cached auth token (gitignored)
```

## VIDEOS data structure

```python
VIDEOS = [
    {
        "num": 1,
        "title": "Video Title",
        "file": "scene_dir/1080p15/ClassName.mp4",  # relative to media/videos/
        "description": "One paragraph shown below the video on each slide.",
        "takeaways": [
            "Bullet 1 — one concrete fact",
            "Bullet 2",
            "Bullet 3",
        ],
    },
    ...
]

WIP_VIDEOS = []  # Keep empty for shared deck. Add entries during local iteration only.
```

## Common tasks

### Add or remove a video
Edit the `VIDEOS` list, then run both modes:
```bash
python3 <board_script>.py --mode local   # preview in browser first
python3 <board_script>.py --mode slides  # push to shared deck
```

### Re-upload a re-rendered video
The Drive cache holds the old file ID — delete its key to force re-upload:
```bash
# Edit .drive_video_ids.json and delete the entry for that video's file path
python3 <board_script>.py --mode slides
```
Old Drive files are NOT overwritten on re-upload — they become orphans. Delete
them via `drive.files().delete(fileId="old_id").execute()` if needed.

### Update description or takeaways only
Edit the entry in `VIDEOS`, run `--mode slides`. No Drive upload needed.

### Regenerate HTML board only
```bash
python3 <board_script>.py --mode local
open -a 'Google Chrome' media/output/board.html
```

### Point runs at a different presentation
Update `.slides_presentation_id.json`:
```json
{"presentation_id": "YOUR_PRESENTATION_ID"}
```

## Implementation notes (for building or modifying the generator)

**Stable presentation URL across runs:**
Cache the presentation ID in `.slides_presentation_id.json`. On each run, fetch
the existing presentation to get live slide IDs, build all new slides, then
append `deleteObject` requests for old slides at the end. Delete-at-end is
required — the API rejects requests that would leave zero slides at any point.

**Object ID uniqueness:**
When updating an existing presentation, hardcoded IDs like `"overview_slide"`
clash with surviving slides during the update. Prefix every object ID with a
per-run timestamp:
```python
_p = f"r{int(time.time())}_"
# Use f"{_p}overview_slide", f"{_p}detail_slide_{n}", etc.
```

**Overview grid layout:**
For N videos in a 3-column grid:
- Row pitch 1.2", box height 0.9", starting y=1.8" fits 3 rows in a 5.625" slide (bottom at 5.1")
- Arrow skip at every row break: `if i % 3 == 2: continue` (not just `if i == 2`)

**Drive re-upload pattern:**
Cache Drive file IDs keyed by local file path. On re-render, delete the stale
key — next run uploads the new file. Move new presentations into the videos
Drive folder on creation so everything lives together.

**Auth:**
- Token cached at `.google_token.json` — auto-refreshes
- Delete token file to force re-auth if expired
- Credentials: `client_secret_*.json` in project root (gitignored)
- Required scopes: `presentations`, `drive.file`
