# Terminal ASCII Video Player

Play any video in your terminal as 24-bit TrueColor ASCII art in real time using NumPy and OpenCV.

## Setup

Requires **Python 3.10+** and a TrueColor-capable terminal (Windows Terminal, iTerm2, Alacritty, VS Code, etc.).

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py path/to/video.mp4
```

**Options:**
- `--fps 24` — Override video playback FPS
- `--brightness 1.5` — Adjust video brightness (default: `1.0`)
- `--chars " .:-=+*#%@"` — Use a custom ASCII character gradient (from darkest to brightest)

Press `Ctrl + C` to quit cleanly. *(Tip: Zoom out your terminal font with `Ctrl + -` for higher resolution.)*
