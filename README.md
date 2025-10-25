# Transcription tools

This small workspace contains two helper scripts:

- `mp4_for_mp3.py` — converts an MP4 file to MP3 using moviepy. The script currently uses fixed paths; you can edit it or extend it to accept CLI args.
- `mp3_for_text.py` — transcribes an MP3 using the AssemblyAI SDK. The script will look for the latest `output_audio_*.mp3` file in `~/Downloads` if you don't pass a path.

Requirements

A Python virtual environment is already configured at `.venv` and `requirements.txt` contains the needed packages (moviepy, assemblyai, etc.). To install the dependencies in a new environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

AssemblyAI API key

Set your AssemblyAI API key in the environment or in a `.env` file in the project root. Example:

```bash
export ASSEMBLYAI_API_KEY=your_key_here
```

Or create a `.env` file containing:

```
ASSEMBLYAI_API_KEY=your_key_here
```

Usage

Convert MP4 to MP3 (example):

```bash
/home/pedo-marques/Desktop/transcricao_ia/.venv/bin/python /home/pedo-marques/Desktop/transcricao_ia/mp4_for_mp3.py
```

Transcribe the latest output or a specific file:

```bash
# auto-detect latest output_audio_*.mp3 in ~/Downloads
/home/pedo-marques/Desktop/transcricao_ia/.venv/bin/python /home/pedo-marques/Desktop/transcricao_ia/mp3_for_text.py

# or pass a file explicitly
/home/pedo-marques/Desktop/transcricao_ia/.venv/bin/python /home/pedo-marques/Desktop/transcricao_ia/mp3_for_text.py /home/user/Downloads/output_audio_xxx.mp3
```

Notes

- The script will create `transcription_output.txt` next to the MP3 file.
- For security, keep your API key out of source control.
