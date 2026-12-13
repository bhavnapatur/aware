# aware

# AWARE: Environmental Sound Classification and Haptic Translation

## About AWARE

AWARE is an accessibility-focused project that explores how environmental sounds can be identified and translated into vibration patterns. The goal is to help deaf and hard-of-hearing individuals become more aware of sounds happening around them.

My Original Work focuses on developing two algorithms: a sound classification algorithm and a haptic translation algorithm. The first identifies environmental sounds, while the second converts the detected sound into a corresponding vibration pattern.

## How It Works

AWARE has two main algorithms:

### 1. Sound Classification

I used YAMNet to extract audio features and a Support Vector Machine (SVM) to classify environmental sounds.

The current model recognizes six sound categories:
- Car horns
- Baby crying
- Dog barking
- Knocking
- Glass breaking
- Sirens

### 2. Haptic Translation

The haptic translation algorithm assigns a vibration pattern to each detected sound.

It includes:
- Default vibration patterns for different sounds
- Custom pattern selection
- Adjustable vibration duration and intensity
- Instructions that can be passed to the wearable system

The two algorithms are connected so that a sound classification prediction can be translated into the appropriate vibration instructions.

## Technologies Used

- Python
- TensorFlow
- TensorFlow Hub
- YAMNet
- Scikit-learn
- NumPy
- ESC-50 audio dataset

## Current Results

The sound classification model was evaluated using five-fold cross-validation on 240 audio recordings across six categories.

- Accuracy: 83.75%
- Macro Precision: 0.88
- Macro Recall: 0.84
- Macro F1 Score: 0.8452

The haptic translation tests and full integration test also passed. The integration test checked 240 saved classifier predictions and confirmed that each generated a haptic alert.

## Project Structure

- `data/`: Audio datasets and additional sound recordings.
- `research/`: Dataset sources and research notes.
- `results/`: Model performance, confusion matrices, and testing results.
- `src/`: Sound classification, haptic translation, and integration code.
- `tests/`: Tests for the individual algorithms and their integration.

## Running the Project

Run the sound classification model:

```bash
python src/sound_classification/train_svm.py