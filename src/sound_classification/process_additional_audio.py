
from pathlib import Path
import numpy as np
import librosa
import soundfile as sf

BASE_DIR = Path("data/additional_sounds")
TARGET_SAMPLE_RATE = 16000

def process_category(category):
    original_dir = BASE_DIR / category / "original"
    processed_dir = BASE_DIR / category / "processed"

    processed_dir.mkdir(parents=True, exist_ok=True)

    if not original_dir.exists():
        print(f"Skipping {category}: no original folder")
        return

    audio_files = [
        path for path in original_dir.iterdir()
        if path.suffix.lower() in [".wav", ".flac", ".mp3", ".ogg"]
    ]

    if not audio_files:
        print(f"No audio files found for {category}")
        return

    for audio_file in audio_files:
        output_file = processed_dir / f"{audio_file.stem}_16k.wav"

        if output_file.exists():
            print(f"Already processed: {audio_file.name}")
            continue

        try:
            audio, sr = sf.read(audio_file, dtype="float32")

            if audio.ndim == 2:
                audio = np.mean(audio, axis=1)

            if sr != TARGET_SAMPLE_RATE:
                audio = librosa.resample(
                    audio,
                    orig_sr=sr,
                    target_sr=TARGET_SAMPLE_RATE
                )

            sf.write(
                output_file,
                audio,
                TARGET_SAMPLE_RATE,
                subtype="PCM_16"
            )

            print(f"Processed: {audio_file.name}")

        except Exception as error:
            print(f"Could not process {audio_file.name}: {error}")


if __name__ == "__main__":
    for category in ["doorbell", "smoke_alarm"]:
        process_category(category)
