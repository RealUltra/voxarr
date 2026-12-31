from pathlib import Path
import json
import subprocess

def get_tracks(media_file_path: Path):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-select_streams", "a",
            "-show_entries",
            "stream=index:stream_tags=language:stream_disposition=default",
            "-of", "json",
            str(media_file_path.absolute())
        ],
        capture_output=True,
        text=True,
        check=True
    )

    audio_streams = json.loads(result.stdout)["streams"]

    return audio_streams