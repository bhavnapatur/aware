
import numpy as np
import librosa
import soundfile as sf
from pathlib import Path

TARGET_SAMPLE_RATE = 16000


def load_audio(file_path):
    """
    Load an audio recording and convert it
    to mono at 16,000 Hz for YAMNet.
    """

    audio, sample_rate = sf.read(file_path)

    # Convert stereo audio to mono if necessary
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)

    # Resample from original sample rate to 16 kHz
    if sample_rate != TARGET_SAMPLE_RATE:
        audio = librosa.resample(
            audio,
            orig_sr=sample_rate,
            target_sr=TARGET_SAMPLE_RATE
        )

    return audio.astype(np.float32)


if __name__ == "__main__":

    audio_path = Path(
        "data/ESC-50/ESC-50-master/audio/1-110389-A-0.wav"
    )

    audio = load_audio(audio_path)

    print("PREPROCESSING TEST")
    print("------------------")
    print("New sample rate:", TARGET_SAMPLE_RATE)
    print("New audio shape:", audio.shape)
    print("New duration:", len(audio) / TARGET_SAMPLE_RATE)
    print("Data type:", audio.dtype)
