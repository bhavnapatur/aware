import os

# Must be set before importing TensorFlow
os.environ["TF_USE_LEGACY_KERAS"] = "1"

import tensorflow_hub as hub

YAMNET_URL = "https://tfhub.dev/google/yamnet/1"


def load_yamnet():
    """
    Load the pretrained YAMNet audio classification model.
    """
    print("Loading YAMNet model...")

    model = hub.load(YAMNET_URL)

    print("YAMNet loaded successfully!")

    return model