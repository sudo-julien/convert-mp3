from moviepy import VideoFileClip
import os


def convertir_a_mp3(ruta_cruda):
    try:
        # 🔧 Limpiar ruta de posibles comillas, espacios y símbolos de PowerShell
        ruta_mp4 = ruta_cruda.strip().strip('"').strip("'")

        # Verificar si el archivo existe
        if not os.path.isfile(ruta_mp4):
            print(f"\n❌ No se encontró el archivo: {ruta_mp4}")
            return

        # 🧱 Crear carpeta "Convertido_MP3" en la misma ubicación del video
        carpeta_original = os.path.dirname(ruta_mp4)
        nombre_sin_extension = os.path.splitext(os.path.basename(ruta_mp4))[0]
        carpeta_convertido = os.path.join(carpeta_original, "Convertido_MP3")
        os.makedirs(carpeta_convertido, exist_ok=True)

        # 🧾 Ruta final del mp3
        ruta_mp3 = os.path.join(carpeta_convertido, nombre_sin_extension + ".mp3")

        # 🎬 Convertir
        print(f"\n🎧 Convirtiendo archivo...\n📂 Entrada: {ruta_mp4}")
        video = VideoFileClip(ruta_mp4)
        video.audio.write_audiofile(ruta_mp3, bitrate='320k')

        print(f"\n✅ Conversión completada exitosamente:\n📁 {ruta_mp3}")

    except Exception as e:
        print(f"\n❌ Error al convertir: {e}")

# ===== EJECUCIÓN PRINCIPAL =====
if __name__ == "__main__":
    print("🎧 Convertidor MP4 a MP3 (máxima calidad)\n")
    print("🟢 Arrastra tus archivos uno por uno. Escribe 'salir' para terminar.\n")

    while True:
        ruta_input = input("📁 Arrastra el archivo MP4 aquí y presiona Enter:\n> ").strip()

        # Salir manualmente
        if ruta_input.lower() == "salir":
            print("👋 Programa cerrado. ¡Hasta luego!")
            break

        convertir_a_mp3(ruta_input)
        print("\n-----------------------------------------\n")
