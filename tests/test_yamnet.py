import os
os.environ["TF_USE_LEGACY_KERAS"] = "1"

import tensorflow_hub as hub
from src.sound_classification.preprocessing import load_audio
from pathlib import Path

print("Loading YAMNet...")

yamnet = hub.load("https://tfhub.dev/google/yamnet/1")

print("YAMNet loaded successfully!")

audio_path = Path(
    "data/ESC-50/ESC-50-master/audio/1-110389-A-0.wav"
)

audio = load_audio(audio_path)

print("Processing audio...")

scores, embeddings, spectrogram = yamnet(audio)

print("\nYAMNet TEST RESULTS")
print("-------------------")
print("Audio shape:", audio.shape)
print("Scores shape:", scores.shape)
print("Embeddings shape:", embeddings.shape)
print("Spectrogram shape:", spectrogram.shape)
print("Test completed successfully!")