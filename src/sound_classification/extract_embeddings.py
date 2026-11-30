import os
os.environ["TF_USE_LEGACY_KERAS"] = "1"


import tensorflow as tf


import numpy as np
import pandas as pd

from pathlib import Path
from src.sound_classification.preprocessing import load_audio

from src.sound_classification.yamnet_model import load_yamnet

# Paths
DATASET_DIR = Path("data/ESC-50/ESC-50-master")
AUDIO_DIR = DATASET_DIR / "audio"
METADATA_PATH = DATASET_DIR / "meta/esc50.csv"

OUTPUT_DIR = Path("data/processed/embeddings")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# AWARE target categories currently available in ESC-50
TARGET_CATEGORIES = [
    "siren",
    "door_wood_knock",
    "glass_breaking",
    "crying_baby",
    "dog",
    "car_horn"
]

print("Loading metadata...")
metadata = pd.read_csv(METADATA_PATH)

# Keep only relevant recordings
metadata = metadata[
    metadata["category"].isin(TARGET_CATEGORIES)
].reset_index(drop=True)

print("Recordings found:", len(metadata))

# Load pretrained YAMNet
print("\nLoading YAMNet...")
yamnet = load_yamnet()

embeddings_list = []
labels_list = []
folds_list = []
filenames_list = []

print("\nExtracting embeddings...\n")

for index, row in metadata.iterrows():

    audio_path = AUDIO_DIR / row["filename"]

    # Load and preprocess audio
    audio = load_audio(audio_path)

    # Extract YAMNet embeddings
    scores, embeddings, spectrogram = yamnet(audio)

    # Average embeddings across audio frames
    recording_embedding = tf.reduce_mean(
    embeddings, axis=0
).numpy()

    embeddings_list.append(recording_embedding)
    labels_list.append(row["category"])
    folds_list.append(row["fold"])
    filenames_list.append(row["filename"])

    if (index + 1) % 20 == 0:
        print(f"Processed {index + 1}/{len(metadata)} recordings")

# Convert to arrays
X = np.array(embeddings_list)
y = np.array(labels_list)
folds = np.array(folds_list)
filenames = np.array(filenames_list)

# Save results
np.save(OUTPUT_DIR / "X_embeddings.npy", X)
np.save(OUTPUT_DIR / "y_labels.npy", y)
np.save(OUTPUT_DIR / "folds.npy", folds)
np.save(OUTPUT_DIR / "filenames.npy", filenames)

print("\nEXTRACTION COMPLETE")
print("-------------------")
print("Embedding shape:", X.shape)
print("Labels shape:", y.shape)
print("Folds shape:", folds.shape)
print("Categories:", np.unique(y))
print("Saved to:", OUTPUT_DIR)
