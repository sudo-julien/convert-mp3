#!/usr/bin/env python3
import os
import cv2

# ————— CONFIG —————
INPUT_DIR   = r"C:\Users\nmemi\OneDrive\Escritorio\CursoSubido"
RESOLUTIONS = [720, 480]
EXTS        = (".mp4", ".mov", ".mkv", ".avi")
# ——————————————————

def convert_video(path, resolutions):
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        print(f"[ERROR] no pude abrir {path}")
        return

    fps    = cap.get(cv2.CAP_PROP_FPS) or 30.0
    w_orig = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h_orig = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    ratio  = w_orig / h_orig

    base, _ = os.path.splitext(path)
    fourcc  = cv2.VideoWriter_fourcc(*"mp4v")

    for h in resolutions:
        out_path = f"{base}_{h}p.mp4"
        if os.path.exists(out_path):
            print(f"[SKIP] {out_path} ya existe")
            continue

        w_new = int(h * ratio)
        print(f"[CONVERT] {os.path.basename(path)} → {w_new}×{h} @ {fps:.1f}fps")

        writer = cv2.VideoWriter(out_path, fourcc, fps, (w_new, h))
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frame_resized = cv2.resize(frame, (w_new, h), interpolation=cv2.INTER_AREA)
            writer.write(frame_resized)

        writer.release()

    cap.release()


def main():
    for root, _, files in os.walk(INPUT_DIR):
        for fn in files:
            if fn.lower().endswith(EXTS):
                convert_video(os.path.join(root, fn), RESOLUTIONS)

if __name__ == "__main__":
    main()
