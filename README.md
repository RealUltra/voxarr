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