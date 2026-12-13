# AWARE Final Testing Results

## 1. Sound Classification

- Model: YAMNet embeddings + Support Vector Machine (SVM)
- Dataset: ESC-50
- Sound categories tested: 6
- Total recordings: 240
- Evaluation: 5-fold cross-validation

### Overall Results

- Accuracy: 83.75%
- Macro Precision: 0.88
- Macro Recall: 0.84
- Macro F1 Score: 0.8452
- Correct predictions: 201/240

### Per-Class F1 Scores

| Sound Category | F1 Score |
|---|---:|
| Car Horn | 0.83 |
| Baby Crying | 0.97 |
| Dog Barking | 0.86 |
| Knocking | 0.74 |
| Glass Breaking | 0.71 |
| Siren | 0.96 |

## 2. Haptic Translation Testing

- Tested all 8 default sound-to-pattern mappings.
- Verified that custom patterns can override default patterns.
- Tested vibration duration and intensity.
- Tested invalid intensity handling.
- All 4 haptic translation tests passed.

## 3. Full Integration Testing

- Tested 240 saved classifier predictions.
- Connected the 6 classifier categories to their corresponding AWARE sound categories.
- Verified that every prediction generated a valid haptic alert.
- All full integration tests passed.

## 4. Limitations

- The classifier currently recognizes 6 sound categories.
- Smoke alarms and doorbells have not been evaluated by the classifier.
- Testing used saved dataset predictions rather than live microphone input.
- Physical wristband and Bluetooth testing are outside the scope of this Original Work.
- Custom pattern preferences currently remain in memory and are not permanently saved.
- Human testing is still needed to determine whether users can reliably distinguish the vibration patterns.