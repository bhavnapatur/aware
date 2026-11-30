
# AWARE OW - Experiment Log

## Experiment 1: YAMNet + SVM Baseline

**Date:** November 28, 2026  
**Experiment Type:** Environmental Sound Classification  
**Status:** Completed

---

## 1. Objective

The objective of this experiment was to establish a baseline environmental sound classification model for AWARE.

The experiment tested whether pretrained YAMNet audio embeddings combined with a Support Vector Machine (SVM) could accurately distinguish between six environmental sound categories.

This baseline will serve as a reference point when evaluating future classification approaches, including a custom Convolutional Neural Network (CNN).

## 2. Dataset

**Dataset:** ESC-50

**Total recordings:** 240

**Audio categories:**
- Car horn
- Crying baby
- Dog barking
- Door knocking
- Glass breaking
- Siren

Each category contained 40 recordings.

**Dataset characteristics:**
- Original sample rate: 44,100 Hz
- Audio duration: 5 seconds per recording
- Audio channels: Mono
- Cross-validation: Five predefined ESC-50 folds

Each fold contained 48 recordings across the six selected categories.

**Dataset limitation:** ESC-50 did not contain dedicated smoke alarm or doorbell categories. Additional audio recordings will be needed to include these sounds in future experiments.

## 3. Methodology

### Step 1: Audio preprocessing

Audio recordings were loaded and converted to:
- Mono audio
- 16,000 Hz sample rate
- 32-bit floating-point format

This preprocessing prepared the recordings for YAMNet.

### Step 2: Feature extraction using YAMNet

Google's pretrained YAMNet model was used to extract audio embeddings.

YAMNet generated 1,024-dimensional embeddings for audio frames. The frame-level embeddings were averaged to produce one 1,024-dimensional feature vector per recording.

**Output:** 240 embeddings, each containing 1,024 features.

### Step 3: Classification using SVM

A Support Vector Machine was trained using the extracted embeddings.

The classifier used:
- Algorithm: Support Vector Machine
- Kernel: RBF
- C: 1.0
- Gamma: Scale
- Feature scaling: StandardScaler

### Step 4: Model evaluation

Five-fold cross-validation was performed using the original ESC-50 fold assignments.

For each iteration, four folds were used for training and the remaining fold was used for testing.

Predictions from all five test folds were combined to calculate the final classification metrics.

## 4. Results

| Metric | Result |
|---|---:|
| Overall accuracy | 83.75% |
| Macro precision | 0.88 |
| Macro recall | 0.84 |
| Macro F1-score | 0.85 |
| Total recordings evaluated | 240 |
| Correct predictions | 201 |
| Incorrect predictions | 39 |

### Per-category performance

| Sound category | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Car horn | 0.89 | 0.78 | 0.83 |
| Crying baby | 1.00 | 0.95 | 0.97 |
| Dog barking | 1.00 | 0.75 | 0.86 |
| Door knocking | 0.87 | 0.65 | 0.74 |
| Glass breaking | 0.56 | 0.97 | 0.71 |
| Siren | 1.00 | 0.93 | 0.96 |

## 5. Confusion Matrix

The confusion matrix records the actual category against the model's predicted category.

| Actual / Predicted | Car horn | Baby | Dog | Knocking | Glass | Siren |
|---|---:|---:|---:|---:|---:|---:|
| Car horn | 31 | 0 | 0 | 0 | 9 | 0 |
| Baby | 1 | 38 | 0 | 1 | 0 | 0 |
| Dog | 0 | 0 | 30 | 2 | 8 | 0 |
| Knocking | 0 | 0 | 0 | 26 | 14 | 0 |
| Glass | 0 | 0 | 0 | 1 | 39 | 0 |
| Siren | 3 | 0 | 0 | 0 | 0 | 37 |

## 6. Initial Observations

Several patterns appeared in the classification results:

1. **Crying baby:** The model performed well, correctly identifying 38 out of 40 recordings.

2. **Siren:** The model correctly identified 37 out of 40 recordings.

3. **Glass breaking:** The model identified 39 out of 40 actual glass-breaking recordings. However, its precision was only 0.56 because it incorrectly classified other sounds as glass breaking.

4. **Door knocking:** This category had the lowest recall at 0.65. Fourteen door-knocking recordings were incorrectly classified as glass breaking.

5. **Dog barking and car horns:** Both categories also had recordings incorrectly classified as glass breaking.

The model appears to have difficulty distinguishing certain sharp or transient sounds.

## 7. Limitations

- The experiment included only six of AWARE's intended eight sound categories.
- Each category contained only 40 recordings.
- The dataset may not fully represent real-world environmental sound conditions.
- The classifier has not yet been tested in live microphone environments.
- The model's predictions have not been validated for safety-critical use.
- The haptic translation algorithm has not yet been integrated into this experiment.

## 8. Next Steps

1. Investigate recordings incorrectly classified as glass breaking.
2. Identify additional licensed smoke alarm and doorbell audio datasets.
3. Explore ways to improve classification performance.
4. Develop a custom CNN using mel-spectrograms.
5. Compare the CNN results against this YAMNet + SVM baseline.
6. Evaluate false positives, false negatives, and inference time.

## 9. Conclusion

The first experiment established a working environmental sound classification baseline using YAMNet embeddings and an SVM classifier.

The model achieved 83.75% accuracy across six sound categories using five-fold cross-validation.

Although the initial results demonstrate that the approach can distinguish several environmental sounds, classification errors remain, particularly between glass breaking, door knocking, dog barking, and car horns.

Further experimentation is necessary to improve reliability and expand the classifier to all eight intended AWARE sound categories.
