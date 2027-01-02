from pathlib import Path
import subprocess
import numpy as np
import torch

from ..constants import AUDIO_CHUNK_SIZE_SECONDS
from .languages import get_language_name
from .ffprobe import get_streams

def load_track(media_path: Path, track_index: int, start: int, duration=AUDIO_CHUNK_SIZE_SECONDS) -> torch.Tensor:
    result = subprocess.run([
        "ffmpeg",
        "-v", "error",
        "-ss", str(start),
        "-i", str(media_path.absolute()),
        "-map", f"0:{track_index}",
        "-t", str(duration),
        "-ac", "2",
        "-ar", "44100",
        "-f", "f32le",
        "pipe:1"
    ], capture_output=True, check=True)

    audio = np.frombuffer(result.stdout, dtype="<f4")

    return torch.from_numpy(audio.reshape(-1, 2).T.copy())

def stream_audio(output_path: Path):
    return subprocess.Popen(
        [
            "ffmpeg",
            "-y",
            "-v", "error",

            "-f", "f32le",
            "-ar", "44100",
            "-ac", "2",
            "-i", "pipe:0",

            f"-c:a", "aac",
            f"-b:a", "192k",

            str(output_path.absolute())
        ],
        stdin=subprocess.PIPE
    )

def add_no_music_tracks(
    media_path: Path,
    output_path: Path,
    new_tracks: dict[int, Path]
):
    '''
    **new_tracks**
    Key: Track index of original track
    Value: Path to new track
    '''

    streams = get_streams(media_path)

    inputs = ["-i", str(media_path.absolute())]
    mapping = []
    metadata = []
    dispositions = ["-disposition:a", "-default"]

    input_indices = {}
    output_index = 0

    # Register the new audio files as FFmpeg inputs.
    for input_index, (index, path) in enumerate(new_tracks.items(), start=1):
        inputs.extend(["-i", str(path.absolute())])
        input_indices[index] = input_index

    # Map the streams in the desired output order.
    for stream in streams:
        index = stream["index"]

        # Insert the No Music track before its original.
        if stream["codec_type"] == "audio" and index in new_tracks:
            language = stream.get("tags", {}).get("language", "und")
            title = f"{get_language_name(language)} (No Music)"

            mapping.extend([
                "-map", f"{input_indices[index]}:a:0"
            ])

            metadata.extend([
                f"-metadata:s:{output_index}", f"language={language}",
                f"-metadata:s:{output_index}", f"title={title}"
            ])

            dispositions.extend([
                f"-disposition:{output_index}", "+default"
            ])

            output_index += 1

        # Insert the original stream.
        mapping.extend(["-map", f"0:{index}"])
        output_index += 1

    subprocess.run(
        [
            "ffmpeg",
            "-v", "error",
            *inputs,
            *mapping,
            "-c", "copy",
            *metadata,
            *dispositions,
            str(output_path.absolute())
        ],
        check=True
    )