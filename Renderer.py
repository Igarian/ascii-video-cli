import numpy as np
import cv2
import sys


class Renderer:
    def __init__(
            self,
            size: list[int, int],
            ascii_chars="",
            brightness=1.0
        ):
        self.width, self.height = size

        default_chars = " .'`^\",:;Il!i~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
        self.ascii_chars = np.array(list(ascii_chars or default_chars))

        self.brightness = brightness


    def render(self, raw_frame) -> None:
        """Render frame to the terminal."""
        sys.stdout.write("\033[H" + self.convert(raw_frame))
        sys.stdout.flush()


    def convert(self, raw_frame) -> str:
        """Convert a raw BGR frame into an ANSI-colored ASCII string."""
        resized = cv2.resize(raw_frame, (self.width, self.height))

        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

        if self.brightness != 1.0:
            rgb = np.clip(rgb.astype(np.float32) * self.brightness, 0, 255).astype(np.uint8)
        
        r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]

        brightness = (0.299 * r + 0.587 * g + 0.114 * b).astype(np.int32)
        indices = brightness * len(self.ascii_chars) // 256
        chars = self.ascii_chars[indices]

        prefix = np.char.add("\033[38;2;", r.astype(str))
        prefix = np.char.add(prefix, ";")
        prefix = np.char.add(prefix, g.astype(str))
        prefix = np.char.add(prefix, ";")
        prefix = np.char.add(prefix, b.astype(str))
        prefix = np.char.add(prefix, "m")

        colored_chars = np.char.add(prefix, chars)
        lines = ["".join(row) for row in colored_chars]

        return "\n".join(lines) + "\033[0m"