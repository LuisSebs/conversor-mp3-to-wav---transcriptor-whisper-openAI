# Ejecución

Crea el entorno virtual:

```bash
python -m venv whisperenv
```

Activa el entorno virtual:

```bash
.\whisperenv\Scripts\activate
```

Asegurate de tener instalado **ffmpeg** con el siguiente comando:

```bash
ffmpeg -version
```
Sigue los pasos del siguiente [video](https://www.youtube.com/watch?v=JR36oH35Fgg&t=15s) para instalarlo en caso de ser necesario.

Para utilizar **Whisper de OpenAI** instala las dependencias necesarias ejecutando el siguiente comando:

```bash
pip install -r requirements.txt
```

## MP3 a WAV

Para convertir audios `.mp3` en formato `.wav` ejecuta el siguiente comando:

```txt
python converter.py <archivo1> <archivo2> <archivo3> <directorio_de_salida>
```

Ejemplo:

```bash
python converter.py ./mp3/1.mp3 ./mp3/2.mp3 ./mp3/3.mp3 ./mp3/4.mp3 ./wav/
```

## Transcribir WAV

Una vez que tengas los archivos .wav ejecuta el siguiente comando para obtener la transcripcion:

```bash
whisper <archivo1> <archivo2> <archivo3> --language Spanish --model small --output_format txt
```

Ejemplo:

```bash
whisper ./wav/1.wav ./wav/2.wav ./wav/3.wav ./wav/4.wav --language Spanish --model small --output_format txt
```

# Whisper Setup

Esta proyecto utiliza [Whisper](https://github.com/openai/whisper) de OpenAI para transcribir archivo de audio. Al no ser una herramienta nativa de python, debe ser instalada, así que decidi crear un entorno virtual para evitar tenerla instalada de forma global y poder compartir el proyecto.

```bash
python -m venv whisperenv
```

Activamos el entorno virtual

```bash
.\whisperenv\Scripts\activate
```

En repositorio de Whisper indica que es necesario tener instalado **ffmpeg**, puedes comprobar tu instalacion con el siguiente comando:

```bash
ffmpeg -version
```

El repositorio también indica que es necesario tener instalado **rust**, una opción alternativa es instalar la siguiente librería de python:

```bash
pip install setuptools-rust
```

Ahora si instalamos el modelo de inteligencia artificial Whisper

```bash
pip install -U openai-whisper
```
# Recursos
+ [Whisper](https://github.com/openai/whisper)
+ [Whisper OpenAI](https://openai.com/es-419/index/whisper/)
