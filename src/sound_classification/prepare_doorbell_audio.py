
import soundfile as sf
import librosa
import numpy as np

input_path = "data/additional_sounds/doorbell/opengameart_doorbell.wav"
output_path = "data/additional_sounds/doorbell/opengameart_doorbell_16k.wav"

# Load the original audio
audio, sample_rate = sf.read(input_path)

# Convert stereo to mono
if audio.ndim == 2:
    audio = np.mean(audio, axis=1)

# Resample to 16 kHz
audio = librosa.resample(
    audio.astype(np.float32),
    orig_sr=sample_rate,
    target_sr=16000
)

# Save as 16 kHz mono WAV
sf.write(output_path, audio, 16000, subtype="PCM_16")

print("Converted successfully!")
print("New sample rate: 16000 Hz")
print("New channels: 1")
print("New duration:", len(audio) / 16000, "seconds")
