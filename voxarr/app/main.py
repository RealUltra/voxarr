from pathlib import Path
import sys
from pprint import pprint

from .core.probe import get_tracks

def main():
    args = sys.argv

    if len(args) < 2:
        raise Exception("Please specify a media file.")
    
    media_file_path = Path(args[1])

    if not media_file_path.exists():
        raise Exception("Please ensure that the media file exists.")
    
    if len(args) == 4 and args[2] == "--lang":
         languages = args[3].split(",")
    else:
        languages = ["eng"]

    tracks = get_tracks(media_file_path)

    # Filter out only relevant languages
    tracks_language_filter = list(filter(lambda s: s['tags']['language'] in languages, tracks))

    # Defaults for each language only
    tracks_default_filter = {}

    for track in tracks_language_filter:
        lang = track["tags"]["language"]
        default = track['disposition']['default']

        if lang in tracks_default_filter:
            current = tracks_default_filter[lang]
            current_default = current['disposition']['default']

            if current_default == 0 and default == 1:
                tracks_default_filter[lang] = track
        
        else:
            tracks_default_filter[lang] = track

    tracks_filtered = list(tracks_default_filter.values())

    print("Total Tracks:", len(tracks_filtered))

    for i, track in enumerate(tracks_filtered):
        print(f"----------\nTrack {i + 1}\n----------")
        pprint(track)

if __name__ == "__main__":
    main()