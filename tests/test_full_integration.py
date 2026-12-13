
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.integration.main import process_sound_alert
from src.haptic_translation.pattern_mapping import get_default_mappings


# Convert ESC-50 labels into AWARE sound categories
LABEL_MAPPING = {
    "car_horn": "car_horn",
    "crying_baby": "baby_crying",
    "dog": "dog_barking",
    "door_wood_knock": "knocking",
    "glass_breaking": "glass_breaking",
    "siren": "siren",
}


def test_classifier_to_haptic_integration():
    """Test haptic alerts using actual SVM predictions."""

    predictions_file = Path(
        "results/accuracy/yamnet_svm_predictions.csv"
    )

    predictions = pd.read_csv(predictions_file)
    default_mappings = get_default_mappings()

    assert not predictions.empty

    tested_sounds = set()

    for predicted_label in predictions["predicted"]:

        assert predicted_label in LABEL_MAPPING

        aware_sound = LABEL_MAPPING[predicted_label]

        alert = process_sound_alert(
            detected_sound=aware_sound,
            user_mappings={}
        )

        assert alert["sound"] == aware_sound
        assert len(alert["haptic_sequence"]) > 0

        tested_sounds.add(aware_sound)

    assert tested_sounds.issubset(default_mappings.keys())

    print("Total predictions tested:", len(predictions))
    print("AWARE categories tested:", len(tested_sounds))
    print("All classifier predictions generated haptic alerts!")


if __name__ == "__main__":
    test_classifier_to_haptic_integration()
    print("Full integration test passed!")
