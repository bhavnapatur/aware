"""
AWARE - Main system integration.

Connects sound classification with user-customized
haptic notifications.
"""

from src.haptic_translation.haptic_algorithm import (
    generate_haptic_sequence
)


def process_sound_alert(
    detected_sound,
    user_mappings,
    confidence=None
):
    """
    Convert a detected environmental sound into a haptic alert.

    Args:
        detected_sound: Sound category predicted by the classifier.
        user_mappings: User's customized vibration preferences.
        confidence: Optional classifier confidence score.

    Returns:
        A dictionary containing the detected sound and
        its corresponding haptic instructions.
    """

    if not isinstance(detected_sound, str):
        raise TypeError("Detected sound must be a string.")

    detected_sound = detected_sound.strip().lower()

    if confidence is not None:
        if not 0.0 <= confidence <= 1.0:
            raise ValueError("Confidence must be between 0 and 1.")

    haptic_sequence = generate_haptic_sequence(
        user_mappings,
        detected_sound
    )

    return {
        "sound": detected_sound,
        "confidence": confidence,
        "haptic_sequence": haptic_sequence
    }