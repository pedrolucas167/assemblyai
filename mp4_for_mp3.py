from moviepy import AudioFileClip, VideoFileClip
import uuid
import os

def convert_mp4_to_mp3(mp4_file, mp3_file):
    video = VideoFileClip(mp4_file)
    audio = video.audio
    audio.write_audiofile(mp3_file)
    audio.close()
    video.close()

def make_uuid_filename(path):
    """Return path with a short uuid inserted before the extension.

    Example: /tmp/output.mp3 -> /tmp/output_<8hex>.mp3
    """
    base, ext = os.path.splitext(path)
    short = uuid.uuid4().hex[:8]
    return f"{base}_{short}{ext}"


if __name__ == "__main__":
    mp4_file = "/home/pedo-marques/Downloads/entrevista de Boechat com Jô Soares_curta.mp4"
    mp3_file = make_uuid_filename("/home/pedo-marques/Downloads/output_audio.mp3")
    convert_mp4_to_mp3(mp4_file, mp3_file)
    print(f"Converted {mp4_file} to {mp3_file}")

