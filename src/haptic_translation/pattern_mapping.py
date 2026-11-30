
# Default vibration patterns
DEFAULT_PATTERNS = {
    "single_pulse": [1],
    "double_pulse": [1, 0, 1],
    "triple_pulse": [1, 0, 1, 0, 1],
    "long_pulse": [2],
    "short_short_long": [1, 0, 1, 0, 2],
    "long_short_long": [2, 0, 1, 0, 2],
}

# Default notification-to-pattern assignments
DEFAULT_MAPPINGS = {
    "smoke_alarm": "triple_pulse",
    "siren": "long_pulse",
    "doorbell": "double_pulse",
    "knocking": "short_short_long",
    "glass_breaking": "single_pulse",
    "baby_crying": "long_short_long",
    "dog_barking": "triple_pulse",
    "car_horn": "double_pulse",
}


def get_default_mappings():
    """Return a copy of the default notification mappings."""
    return DEFAULT_MAPPINGS.copy()


def get_pattern(pattern_name):
    """Retrieve a vibration pattern by its name."""
    if pattern_name not in DEFAULT_PATTERNS:
        raise ValueError(f"Unknown vibration pattern: {pattern_name}")

    return DEFAULT_PATTERNS[pattern_name].copy()


def set_user_mapping(user_mappings, sound, pattern_name):
    """
    Assign a vibration pattern to a sound for a user.

    User mappings override the default assignments.
    """
    if sound not in DEFAULT_MAPPINGS:
        raise ValueError(f"Unknown sound category: {sound}")

    if pattern_name not in DEFAULT_PATTERNS:
        raise ValueError(f"Unknown vibration pattern: {pattern_name}")

    user_mappings[sound] = pattern_name

    return user_mappings


def get_user_pattern(user_mappings, sound):
    """Get the user's selected pattern, falling back to the default."""
    if sound not in DEFAULT_MAPPINGS:
        raise ValueError(f"Unknown sound category: {sound}")

    pattern_name = user_mappings.get(
        sound,
        DEFAULT_MAPPINGS[sound]
    )

    return get_pattern(pattern_name)