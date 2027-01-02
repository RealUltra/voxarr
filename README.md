# Voxarr

A companion application for Sonarr and Radarr that prepares vocals-only no-music audio tracks for your media based on your requirements.

## Overview

If you a manage a media server and wish to enjoy your TV Shows and Movies without the drums, bass and music in general, Voxarr is for you. It separates vocals using [Demucs](https://github.com/adefossez/demucs) and creates an additional audio track on your media for each language you choose.

## Development

### Requirements

- Python 3.14

### Clone the repository

Clone the repository locally on your computer:

```bash
git clone https://github.com/RealUltra/voxarr.git
```

### Virtual Environment

Create a virtual environment:

**Linux / macOS:**
```bash
python3 -m venv voxarr/.venv
source voxarr/.venv/bin/activate
```

**Windows:**
```bash
python -m venv voxarr\.venv
voxarr\.venv\Scripts\Activate.ps1
```

### Install Dependencies

Install the required dependencies:

```bash
pip install -r voxarr/requirements.txt
```

### Running the application

Start the application with:

```bash
python voxarr.app.main "<YOUR-MEDIA-FILE>" --lang eng,fre
```

- `--lang` is optional. It uses ISO 639-2.

## How is the target audio track selected?

The user can specify one or more languages that they want no music tracks for. If no languages are specified, the default is English.

**If all the specified languages have corresponding audio tracks, for each language:**
- If there are one or more default tracks for that language, the first one is selected.
- If there is no default track for that language, the first track is selected.

**If some but not all the specified languages have corresponding audio tracks:**
- The specified languages with no corresponding audio tracks will be ignored.

**If none of the specified languages has corresponding audio tracks:**
- If there is a default track, The first default track is selected regardless of language.
- If there is no default track, the first track is selected regardless of language.