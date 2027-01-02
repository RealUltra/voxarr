from pathlib import Path

from .ffprobe import get_tracks

def get_relevant_tracks(media_path: Path, languages: list[str]):
    tracks = get_tracks(media_path)

    # Filter out only relevant languages
    tracks_language_filter = list(filter(lambda s: s['tags']['language'] in languages, tracks))

    # If none of the specified languages has corresponding audio tracks
    if not tracks_language_filter:
        if not tracks:
            return []

        for track in tracks:
            if track["disposition"]["default"]:
                return [track]

        return [tracks[0]]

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

    return tracks_filtered