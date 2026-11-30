"""
AWARE - Haptic translation algorithm.

Converts a user's selected vibration pattern into
instructions that can be sent to the wristband.
"""

from src.haptic_translation.pattern_mapping import get_user_pattern


# Default timing settings (milliseconds)
SHORT_PULSE_DURATION = 200
LONG_PULSE_DURATION = 600
PAUSE_DURATION = 250

# Default vibration intensity (0.0 to 1.0)
DEFAULT_INTENSITY = 0.7


def generate_haptic_sequence(
    user_mappings,
    sound,
    intensity=DEFAULT_INTENSITY
):
    """
    Generate motor instructions for a detected sound.

    Each instruction contains:
    - duration_ms: vibration or pause duration
    - intensity: motor strength (0.0 to 1.0)
    - vibration: whether the motor should vibrate
    """

    if not 0.0 <= intensity <= 1.0:
        raise ValueError("Intensity must be between 0.0 and 1.0.")

    pattern = get_user_pattern(user_mappings, sound)

    sequence = []

    for pulse in pattern:
        if pulse == 0:
            sequence.append({
                "vibration": False,
                "duration_ms": PAUSE_DURATION,
                "intensity": 0.0
            })

        elif pulse == 1:
            sequence.append({
                "vibration": True,
                "duration_ms": SHORT_PULSE_DURATION,
                "intensity": intensity
            })

        elif pulse == 2:
            sequence.append({
                "vibration": True,
                "duration_ms": LONG_PULSE_DURATION,
                "intensity": intensity
            })

        else:
            raise ValueError(f"Invalid pulse value: {pulse}")

    return sequence