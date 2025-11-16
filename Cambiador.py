#!/usr/bin/env python3
import os
import sys
import imageio_ffmpeg as iio_ffmpeg
from moviepy.editor import VideoFileClip

# ——————————————
# 1) CONFIGURACIÓN
# ——————————————
# Carpeta raíz donde están tus vídeos:
INPUT_DIR   = r"C:\Users\nmemi\OneDrive\Escritorio\CursoSubido"

# Resoluciones de salida:
RESOLUTIONS = [720, 480]

# Extensiones que procesaremos:
VIDEO_EXTS  = (".mp4", ".mov", ".mkv", ".avi")


# ——————————————
# 2) PUNTEA EL BINARIO DE FFMPEG QUE TRAE imageio-ffmpeg
# ——————————————
# Esto hace que MoviePy use ese ffmpeg sin que tú lo instales.
ffmpeg_path = iio_ffmpeg.get_ffmpeg_exe()
os.environ["FFMPEG_BINARY"] = ffmpeg_path


# ——————————————
# 3) FUNCIÓN DE CONVERSIÓN
# ——————————————
def convert_video(path, resolutions):
    base, ext = os.path.splitext(path)
    try:
        clip = VideoFileClip(path)
    except Exception as e:
        print(f"[ERROR] no pude abrir {path}: {e}")
        return

    for h in resolutions:
        out_path = f"{base}_{h}p{ext}"
        if os.path.exists(out_path):
            print(f"[SKIP] {out_path} ya existe")
            continue
        print(f"[CONVERT] {os.path.basename(path)} → {h}p")
        # Redimensiona manteniendo proporción (width auto):
        clip_resized = clip.resize(height=h)
        # Escribe vídeo con códec H.264 y audio AAC:
        clip_resized.write_videofile(
            out_path,
            codec="libx264",
            audio_codec="aac",
            verbose=False,
            logger=None
        )
    clip.close()


# ——————————————
# 4) RECORRER CARPETA
# ——————————————
def main():
    if not os.path.isdir(INPUT_DIR):
        print(f"Error: no existe la carpeta {INPUT_DIR}")
        sys.exit(1)

    for root, _, files in os.walk(INPUT_DIR):
        for f in files:
            if f.lower().endswith(VIDEO_EXTS):
                full = os.path.join(root, f)
                convert_video(full, RESOLUTIONS)


if __name__ == "__main__":
    main()
