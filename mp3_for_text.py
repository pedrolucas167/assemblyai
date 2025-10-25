import os
import sys
import argparse
import tempfile
import subprocess
import assemblyai as aai
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

def mp3_to_text(mp3_file, language_code="pt-BR"):
    """Transcreve um arquivo MP3 usando AssemblyAI com suporte a português (pt-BR)."""
    api_key = os.getenv("ASSEMBLYAI_API_KEY")
    if not api_key:
        print("❌ Erro: variável ASSEMBLYAI_API_KEY não encontrada no ambiente.")
        print("Crie um arquivo .env com:\nASSEMBLYAI_API_KEY=seu_token_aqui")
        sys.exit(1)

    aai.settings.api_key = api_key

    wav_path = tempfile.mktemp(suffix=".wav")
    subprocess.run(
        ["ffmpeg", "-i", mp3_file, "-ar", "16000", "-ac", "1", wav_path, "-y"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    try:
        config = aai.TranscriptionConfig(
            speech_model=aai.SpeechModel.universal,
            language_code=language_code,
            punctuate=True,
            format_text=True,
        )

        transcriber = aai.Transcriber(config=config)
        transcript = transcriber.transcribe(wav_path)

        if transcript.status == "error":
            print(f"❌ Falha na transcrição: {transcript.error}")
            return None

        return transcript.text

    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transcreve áudio MP3 para texto em pt-BR usando AssemblyAI.")
    parser.add_argument("input", help="Caminho do arquivo MP3")
    parser.add_argument("-o", "--output", help="Arquivo de saída (.txt)")
    args = parser.parse_args()

    mp3_file = args.input
    if not os.path.isfile(mp3_file):
        print(f"❌ Arquivo não encontrado: {mp3_file}")
        sys.exit(1)

    print(f"🎧 Transcrevendo: {mp3_file}")
    text = mp3_to_text(mp3_file, language_code="pt-BR")

    if text:
        out_path = args.output or os.path.splitext(mp3_file)[0] + "_transcricao.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"✅ Transcrição salva em: {out_path}")
    else:
        print("⚠️ Nenhum texto retornado.")
