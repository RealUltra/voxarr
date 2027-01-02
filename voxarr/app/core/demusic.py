from pathlib import Path

import torch
from demucs.api import Separator, save_audio

separator = Separator(model="htdemucs", device="cuda")

def to_audio_bytes(audio: torch.Tensor) -> bytes:
    return (
        audio
        .detach()
        .cpu()
        .transpose(0, 1)
        .contiguous()
        .numpy()
        .astype("<f4", copy=False)
        .tobytes()
    )

def demusic(audio: torch.Tensor) -> bytes:
    _, stems = separator.separate_tensor(audio)
    no_music = stems["vocals"] 
    return to_audio_bytes(no_music)