"""ASCII video art: particles assemble into a video (or photo) of eyes.

Install:  pip install opencv-python numpy pygame
Run:      python ascii_eyes.py eyes.mp4
Keys:     SPACE = replay the intro, ESC = quit
"""
import sys
import cv2
import numpy as np
import pygame

CHARS = " .:-=+*#%@"      # dark -> bright
COLS = 160                # more columns = more detail, but slower
CELL_W, CELL_H = 7, 9     # size of one character cell in pixels
INTRO = 3.0               # seconds for particles to assemble
MAX_FRAMES = 600
TINT = (235, 225, 205)    # warm off-white


def load_video_frames(path, cols):
    cap = cv2.VideoCapture(path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    raw = []
    while len(raw) < MAX_FRAMES:
        ok, frame = cap.read()
        if not ok:
            break
        h, w = frame.shape[:2]
        rows = max(1, int(cols * h / w * CELL_W / CELL_H))
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        raw.append(cv2.resize(gray, (cols, rows), interpolation=cv2.INTER_AREA))
    cap.release()
    if not raw:
        sys.exit(f"Error: could not read any frames from '{path}'")

    # One contrast range for the whole clip, so it doesn't flicker
    stack = np.stack(raw).astype(np.float32)
    lo, hi = np.percentile(stack, 2), np.percentile(stack, 98)
    norm = np.clip((stack - lo) / max(hi - lo, 1), 0, 1) ** 1.1
    return (norm * (len(CHARS) - 1)).astype(np.int16), fps


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "eyes.mp4"
    print("Loading and processing video frames...")
    frames, fps = load_video_frames(path, COLS)
    rows, cols = frames.shape[1:]
    W, H = cols * CELL_W, rows * CELL_H

    pygame.init()
    screen = pygame.display.set_mode((W, H), pygame.SCALED | pygame.RESIZABLE)
    pygame.display.set_caption("ASCII eyes")
    font = pygame.font.SysFont("consolas,couriernew,monospace", 11, bold=True)
    glyphs = []
    for i, ch in enumerate(CHARS):
        shade = 0.45 + 0.55 * i / (len(CHARS) - 1)
        glyphs.append(font.render(ch, True, [int(c * shade) for c in TINT]))

    ys, xs = np.mgrid[0:rows, 0:cols]
    home = np.stack([xs.ravel() * CELL_W, ys.ravel() * CELL_H], 1).astype(np.float32)
    rng = np.random.default_rng()

    def scatter():
        start = rng.uniform((0, 0), (W, H), home.shape).astype(np.float32)
        delay = rng.uniform(0, 0.35, len(home))
        return start, delay, pygame.time.get_ticks()

    start, delay, t0 = scatter()
    clock = pygame.time.Clock()
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
                pygame.quit()
                return
            if e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                start, delay, t0 = scatter()

        t = (pygame.time.get_ticks() - t0) / 1000
        # the video starts playing once the particles have landed
        idx = int(max(0, t - INTRO) * fps) % len(frames)
        chars = frames[idx].ravel()

        p = np.clip((t / INTRO - delay) / 0.65, 0, 1)
        p = (p * p * (3 - 2 * p))[:, None]          # smooth ease in/out
        pos = start + (home - start) * p

        screen.fill((8, 8, 8))
        visible = np.nonzero(chars)[0]
        screen.blits([(glyphs[chars[i]], (pos[i, 0], pos[i, 1])) for i in visible], False)
        pygame.display.flip()
        clock.tick(30)


if __name__ == "__main__":
    main()
