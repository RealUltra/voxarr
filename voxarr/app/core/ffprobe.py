from pathlib import Path
import json
import subprocess

def get_tracks(media_path: Path):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-select_streams", "a",
            "-show_entries",
            "stream=index,duration:stream_tags=language,DURATION:stream_disposition=default",
            "-of", "json",
            str(media_path.absolute())
        ],
        capture_output=True,
        text=True,
        check=True
    )

    tracks = json.loads(result.stdout)["streams"]

    for track in tracks:
        duration = track.get("duration")
        
        if duration in (None, "N/A"):
            duration = track["tags"].pop("DURATION")
            h, m, s = duration.split(":")
            duration = int(h) * 3600 + int(m) * 60 + float(s)
        
        track["duration"] = float(duration)

    return tracks

def get_streams(media_path: Path):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries",
            "stream=index,codec_type:stream_tags=language",
            "-of", "json",
            str(media_path.absolute())
        ],
        capture_output=True,
        text=True,
        check=True
    )

    streams = json.loads(result.stdout)["streams"]
    
    return streams