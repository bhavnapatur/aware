import sys
from pathlib import Path

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))


from src.haptic_translation.haptic_algorithm import generate_haptic_sequence
from src.haptic_translation.pattern_mapping import (
    get_default_mappings,
    set_user_mapping
)
from src.integration.main import process_sound_alert


def test_default_doorbell_pattern():
    """Check that a doorbell uses its default double-pulse pattern."""
    result = process_sound_alert("doorbell", {}, 0.95)

    pulses = [
        step for step in result["haptic_sequence"]
        if step["vibration"]
    ]

    assert len(pulses) == 2
    assert result["sound"] == "doorbell"


def test_custom_doorbell_pattern():
    """Check that a user's custom pattern overrides the default."""
    preferences = {}
    set_user_mapping(preferences, "doorbell", "triple_pulse")

    result = process_sound_alert("doorbell", preferences, 0.95)

    pulses = [
        step for step in result["haptic_sequence"]
        if step["vibration"]
    ]

    assert len(pulses) == 3


def test_all_eight_sound_categories():
    """Check that every intended sound has a default mapping."""
    mappings = get_default_mappings()

    expected_sounds = {
        "smoke_alarm",
        "siren",
        "doorbell",
        "knocking",
        "glass_breaking",
        "baby_crying",
        "dog_barking",
        "car_horn"
    }

    assert set(mappings.keys()) == expected_sounds

    for sound in expected_sounds:
        sequence = generate_haptic_sequence({}, sound)
        assert len(sequence) > 0


def test_invalid_intensity():
    """Check that intensity values outside the valid range are rejected."""
    try:
        generate_haptic_sequence({}, "doorbell", intensity=1.5)
    except ValueError:
        return

    raise AssertionError("Invalid intensity was not rejected.")


if __name__ == "__main__":
    test_default_doorbell_pattern()
    test_custom_doorbell_pattern()
    test_all_eight_sound_categories()
    test_invalid_intensity()

    print("All haptic translation tests passed!")
