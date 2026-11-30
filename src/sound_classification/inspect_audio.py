
import pandas as pd
import soundfile as sf
from pathlib import Path

metadata_path = Path("data/ESC-50/ESC-50-master/meta/esc50.csv")
audio_folder = Path("data/ESC-50/ESC-50-master/audio")

df = pd.read_csv(metadata_path)

target_categories = [
    "siren",
    "door_wood_knock",
    "glass_breaking",
    "crying_baby",
    "dog",
    "car_horn"
]

target_df = df[df["category"].isin(target_categories)]

print("AUDIO FILE INSPECTION")
print("---------------------")

for _, row in target_df.head(10).iterrows():
    audio_path = audio_folder / row["filename"]

    audio, sample_rate = sf.read(audio_path)

    duration = len(audio) / sample_rate

    print(f"\nFile: {row['filename']}")
    print(f"Category: {row['category']}")
    print(f"Sample rate: {sample_rate} Hz")
    print(f"Duration: {duration:.2f} seconds")
    print(f"Shape: {audio.shape}")

print("\nTOTAL AUDIO FILES CHECKED:", min(10, len(target_df)))
