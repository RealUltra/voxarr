from pathlib import Path
import sys
from pprint import pprint
from tqdm import tqdm

from .constants import AUDIO_CHUNK_SIZE_SECONDS
from .literals import STAGING_DIR, OUTPUT_DIR
from .core.tracks import get_relevant_tracks
from .core.ffmpeg import load_track, stream_audio, add_no_music_tracks
from .core.demusic import demusic
from .core.languages import get_language_name, is_valid_language

def main():
    args = sys.argv

    if len(args) < 2:
        raise Exception("Please specify a media file.")
    
    media_path = Path(args[1])

    if not media_path.exists():
        raise Exception("Please ensure that the media file exists.")
    
    if len(args) == 4 and args[2] == "--lang":
        languages = list(dict.fromkeys(args[3].split(",")))
        for lang in languages[:]:
            if not is_valid_language(lang):
                languages.remove(lang)
                print(f"[WARNING] Language '{lang}' not recognized. Removing.")
    else:
        languages = ["eng"]
        print("[INFO] No languages specified. Defaulting to English.")

    if not languages:
        languages = ["eng"]
        print("[INFO] No valid languages. Defaulting to English.")

    # Get the relevant tracks
    relevant_tracks = get_relevant_tracks(media_path, languages)

    print(f"----------------\nTotal Tracks: {len(relevant_tracks)}\n----------------")

    # Prepare the output path
    output_path = OUTPUT_DIR / (media_path.stem + "_No_Music" + media_path.suffix)

    new_tracks: dict[int, Path] = {}

    for i, track in enumerate(relevant_tracks):
        start = 0
        track_index = track["index"]
        track_duration = track["duration"]
        language = track["tags"]["language"]

        track_output_path = STAGING_DIR / f"{media_path.stem}_track_{track_index}_no_music.mka"
        new_tracks[track_index] = track_output_path

        process = stream_audio(track_output_path)

        with tqdm(
            total=track_duration, 
            desc=f"Track {i + 1} ({get_language_name(language)})",
            unit="s",
            dynamic_ncols=True
        ) as progress:
            while start < track_duration:
                chunk = load_track(media_path, track["index"], start=start)
                no_music_chunk = demusic(chunk)
                process.stdin.write(no_music_chunk)
                progress.update(min(AUDIO_CHUNK_SIZE_SECONDS, track_duration - start))
                start += AUDIO_CHUNK_SIZE_SECONDS

        process.stdin.close()
        process.wait()
    
    add_no_music_tracks(media_path, output_path, new_tracks)

    for track_path in new_tracks.values():
        track_path.unlink(missing_ok=True)

if __name__ == "__main__":
    main()