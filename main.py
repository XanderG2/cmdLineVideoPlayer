import cv2
import sys
import time


cache = {}


def getcol(r, g, b):
    key = (r, g, b)
    if key not in cache:
        cache[key] = f"\033[48;2;{r};{g};{b}m  "
    return cache[key]


def process_video(path: str):
    cap = cv2.VideoCapture(path)

    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)

    start_time = time.time()
    frame_index = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_index % 2 == 1:
            frame_index += 1
            continue

        frame = cv2.resize(frame, (144, 256))

        rgbframe = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        height, width, _ = rgbframe.shape

        targettime = frame_index / fps
        currenttime = time.time() - start_time
        delay = targettime - currenttime

        if delay > 0:
            time.sleep(delay)

        rows = []
        for y in range(height):
            row = []
            for x in range(width):
                r, g, b = rgbframe[y][x]
                row.append(getcol(r, g, b))
            rows.append("".join(row) + "\033[0m")

        sys.stdout.write("\n".join(rows))
        sys.stdout.write(f"\r\033[{height}A")
        sys.stdout.flush()

        frame_index += 1

    cap.release()
    print("\nDone.")


if __name__ == "__main__":
    videopath = "video3.mp4"
    process_video(videopath)
