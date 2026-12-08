# NostalgiaBox

A clean-room, cross-platform personal media scheduler that recreates the feel of late-1990s/2000s television channels using media the user legally owns. It bundles no shows, commercials, artwork, or copyrighted media.

## Browser demo

Run `python -m pip install -r requirements.txt`, then `python app.py`, and open `http://127.0.0.1:5002`. Add/remove media, create channels, and generate schedules in the live UI.

## Target platforms

- Current: spare Windows laptop connected to a television through HDMI
- Planned: Raspberry Pi/Linux

## Current MVP

- Import/index local media from a USB drive or folder.
- Add and remove shows from a SQLite library.
- Create simulated channels such as Kids Public TV, Junior, After School, and Weekend Mix.
- Schedule episodes with optional user-supplied interstitials.
- Filter content by parental rating with a PIN-protected settings check.
- Produce a playable schedule as JSON.

## Run

```bash
python nostalgiabox.py --db nostalgia.db init
python nostalgiabox.py --db nostalgia.db import-media D:\\Media
python nostalgiabox.py --db nostalgia.db add-channel "Weekend Mix" TV-Y7
python nostalgiabox.py --db nostalgia.db schedule "Weekend Mix" --minutes 120
python -m unittest discover -s tests -v
```

Run `python seed_demo.py` to create a fictional library and schedule without providing media.

## Roadmap

- Ten-foot TV interface
- VLC/mpv playback adapter
- Keyboard and USB remote mapping
- Seasonal skins, including an original nostalgic Halloween theme
- Channel guide and resume-after-restart
- Containerized Raspberry Pi deployment

