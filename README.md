# ASCII Eyes

Turns a video (or photo) of eyes into ASCII art. Particles fly in and assemble into the picture, then the video plays as characters.

## What you need

- Python 3.9 or newer ([python.org/downloads](https://www.python.org/downloads/)). On Windows, tick **"Add Python to PATH"** during install.
- A short video of eyes (an `.mp4`), or a photo (`.jpg` / `.png`).
- The file `ascii_eyes.py`.

## Steps

1. **Make a folder** and put `ascii_eyes.py` and your video in it. Rename the video to `eyes.mp4` to keep things simple.

2. **Open a terminal in that folder.**
   - Windows: open the folder, click the address bar, type `cmd`, press Enter.
   - Or in VS Code: File → Open Folder, then Terminal → New Terminal.

3. **Install the libraries** (one time only):

   ```
   pip install opencv-python numpy pygame
   ```

4. **Run it:**

   ```
   python ascii_eyes.py eyes.mp4
   ```

   Use your own file name if it is different, for example `python ascii_eyes.py my_video.mp4`.

5. **Watch.** A window opens, the particles assemble, and the video plays.

## Controls

| Key | Action |
|-----|--------|
| Space | Replay the particle intro |
| Esc | Quit |

## Settings

Open `ascii_eyes.py` in a text editor and change these values near the top:

| Setting | What it does | Try |
|---------|--------------|-----|
| `COLS` | Detail level. Higher is sharper but slower | 120 (faster) to 200 (sharper) |
| `INTRO` | Seconds the particles take to assemble | 2 to 5 |
| `TINT` | Text colour as (R, G, B) | `(120, 255, 160)` for green |
| `MAX_FRAMES` | Maximum video frames loaded | Lower it if the video is long |

## Troubleshooting

- **`python` is not recognized:** try `py ascii_eyes.py eyes.mp4` or `python3 ascii_eyes.py eyes.mp4`. If that fails, reinstall Python with "Add to PATH" ticked.
- **`pip` is not recognized:** use `python -m pip install opencv-python numpy pygame`.
- **Error: could not read any frames:** the file name or path is wrong, or the video format is unsupported. Check the spelling, or convert the video to `.mp4`.
- **Window is too big for the screen:** lower `COLS` (for example 110).
- **Runs slowly:** lower `COLS` or `MAX_FRAMES`.
- **Picture looks washed out:** use a video with good lighting and a tight close-up of the eyes.
