# AWARE Final Testing Results

## 1. Sound Classification

The sound classification model uses YAMNet to extract audio features and an SVM to classify them.

- Model: YAMNet embeddings + Support Vector Machine (SVM)
- Dataset: ESC-50
- Sound categories tested: 6
- Total recordings: 240
- Evaluation method: 5-fold cross-validation

### Overall Results

- Accuracy: 83.75%
- Macro Precision: 0.88
- Macro Recall: 0.84
- Macro F1 Score: 0.8452
- Correct predictions: 201 out of 240

### Per-Class F1 Scores

| Sound Category | F1 Score |
|---|---:|
| Car Horn | 0.83 |
| Baby Crying | 0.97 |
| Dog Barking | 0.86 |
| Knocking | 0.74 |
| Glass Breaking | 0.71 |
| Siren | 0.96 |

The model performed best on baby crying and sirens. Glass breaking and knocking had the lowest F1 scores, showing that these sounds were more difficult for the classifier to identify consistently.

## 2. Haptic Translation Testing

I tested the haptic translation algorithm separately to make sure each sound category produced the correct vibration instructions.

- Tested all 8 default sound-to-pattern mappings.
- Checked that custom patterns could override the default patterns.
- Tested vibration duration and intensity.
- Checked how the algorithm handled invalid intensity values.
- All 4 haptic translation tests passed.

## 3. Full Integration Testing

After testing the algorithms separately, I tested how they worked together.

- Used 240 saved predictions from the sound classification model.
- Connected the 6 classifier labels to their corresponding AWARE sound categories.
- Checked that every prediction generated valid haptic instructions.
- The full integration test passed.

This test used saved classifier predictions rather than live microphone input. It verified that the output from the classification stage could be passed to the haptic translation algorithm successfully.

## 4. Limitations

There are still some limitations to the current algorithms:

- The classifier currently recognizes only 6 sound categories.
- Smoke alarms and doorbells have additional recordings, but they have not been evaluated by the classifier.
- The classification test used saved dataset recordings rather than live microphone input.
- Physical wristband and Bluetooth testing are part of the Final Product, not this Original Work.
- Custom pattern preferences are currently stored in memory and are not permanently saved.
- Human testing is still needed to find out whether users can reliably distinguish the different vibration patterns.