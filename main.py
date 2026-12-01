from Renderer import Renderer
import shutil
import cv2
import sys
import time
import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="Play a video as colored ASCII art in the terminal.")
    parser.add_argument("path", help="Path to the video file (e.g., video.mp4)")
    parser.add_argument("--fps", type=float, default=None, help="Override video FPS")
    parser.add_argument("--brightness", type=float, default=1.0, help="Make video brighter")
    parser.add_argument("--chars", type=str, default=None, help="Custom ASCII symbols(from darkes to brightest)")
    return parser.parse_args()


def main():
    args = parse_args()

    cap = cv2.VideoCapture(args.path)
    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    fps = args.fps or cap.get(cv2.CAP_PROP_FPS) or 30
    frame_duration = 1.0 / fps

    cols, rows = shutil.get_terminal_size()
    size = (cols, rows - 1)

    renderer = Renderer(
        size,
        brightness=args.brightness,
        ascii_chars=args.chars
    )

    sys.stdout.write("\033[2J\033[?25l")
    sys.stdout.flush()

    try:
        while cap.isOpened():
            start_time = time.perf_counter()

            ret, raw_frame = cap.read()
            if not ret:
                break

            renderer.render(raw_frame)

            elapsed = time.perf_counter() - start_time
            sleep_time = frame_duration - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)
    finally:
        cap.release()
        sys.stdout.write("\033[?25h\033[0m\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()