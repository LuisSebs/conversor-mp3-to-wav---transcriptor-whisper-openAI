import sys
import subprocess
from pathlib import Path

def convert_mp3_to_wav(files: list[str], output_dir: str) -> None:
    """
    Convierte un listado de archivos mp3 a wav

    Parameters:
    -----------

    files: arreglo a convertir
    output_dir: directorio de salida
    """

    output_dir_path = Path(output_dir)
    output_dir_path.mkdir(exist_ok=True) # crea la carpeta si no existe

    try:
        for file in files:
            file_path = Path(file)

            # Nombre de salida del archivo
            output_name = file_path.stem + ".wav"

            # Ruta de salida del archivo
            output_path = output_dir_path / output_name
            
            # Estructura del comando
            command = [
                'ffmpeg', 
                '-i', str(file_path),
                '-acodec', 'pcm_s16le', 
                '-ar', '44100', 
                '-ac', '2', 
                str(output_path)
            ]

            # Ejecutar el comando
            subprocess.run(command, check=True)
            print(f"Conversion exitosa: {output_path}")
    except Exception as e:
        print(f"Ocurrio un error al convertir: {e}")

if __name__ == "__main__":
    files = sys.argv[1:-1]
    output_dir = sys.argv[-1]
    convert_mp3_to_wav(files, output_dir)

