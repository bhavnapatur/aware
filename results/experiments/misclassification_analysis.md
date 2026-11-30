
# AWARE - Misclassification Analysis

## 1. Experiment Overview

**Experiment:** YAMNet + SVM Baseline  
**Dataset:** ESC-50  
**Total recordings evaluated:** 240  
**Correct predictions:** 201  
**Incorrect predictions:** 39  
**Overall accuracy:** 83.75%

## 2. Objective

The objective of this analysis is to investigate incorrect predictions made by the initial AWARE environmental sound classification model.

By examining misclassified recordings, the goal is to identify patterns in the model's errors and determine areas that may need improvement in future experiments.

## 3. Main Misclassification Pattern

The most noticeable pattern was that the classifier frequently predicted glass breaking when the actual recording belonged to another sound category.

The confusion matrix showed the following results:

| Actual sound | Incorrectly predicted as glass breaking |
|---|---:|
| Car horn | 9 |
| Dog barking | 8 |
| Door knocking | 14 |
| **Total** | **31** |

These 31 predictions represented approximately 79.5% of all 39 incorrect predictions.

Glass breaking had a recall of 0.97 but a precision of only 0.56. This indicates that the model identified most actual glass-breaking recordings but also incorrectly labeled many other sounds as glass breaking.

## 4. Audio Inspection

Three incorrectly classified recordings were selected for manual inspection.

### Recording 1: Dog Barking

- **Filename:** `1-100032-A-0.wav`
- **Actual category:** Dog barking
- **Predicted category:** Glass breaking
- **What I heard:** A high-pitched dog barking sound.
- **Possible reason for misclassification:** The sharp, high-pitched characteristics of the barking may have contributed to the model confusing it with glass breaking.

### Recording 2: Door Knocking

- **Filename:** `1-103995-A-30.wav`
- **Actual category:** Door knocking
- **Predicted category:** Glass breaking
- **What I heard:** A knocking sound on what sounded like a different type of wood.
- **Possible reason for misclassification:** Differences in the wood and the sharp impact of the knocks may have made the recording harder to distinguish from glass-breaking sounds.

### Recording 3: Car Horn

- **Filename:** `1-17124-A-43.wav`
- **Actual category:** Car horn
- **Predicted category:** Glass breaking
- **What I heard:** A loud car horn with an unusual, almost heat-distorted or strained sound.
- **Possible reason for misclassification:** The unusual tonal quality and loudness may have contributed to the model confusing it with glass breaking.

## 5. Initial Findings

The three inspected recordings revealed some characteristics that may contribute to classification errors.

- The dog recording contained high-pitched barking.
- The door-knocking recording had a distinct wooden impact sound.
- The car horn recording sounded unusually loud and strained.

These observations suggest that differences in pitch, impact characteristics, and sound quality may be worth investigating in future experiments.

However, listening to three recordings is not enough to establish the exact cause of the classification errors.

## 6. Potential Improvements

The following areas could be investigated in future experiments:

1. Evaluate different SVM hyperparameters to determine whether classification performance improves.
2. Explore audio preprocessing techniques that may help distinguish similar sound characteristics.
3. Investigate additional training recordings to increase dataset diversity.
4. Compare YAMNet + SVM against a custom CNN trained using mel-spectrograms.
5. Analyze false positives and false negatives for each sound category.

These are potential improvements and have not yet been experimentally validated.

## 7. Conclusion

The initial YAMNet + SVM classifier achieved 83.75% accuracy across six environmental sound categories.

However, the analysis revealed that glass breaking was frequently overpredicted, particularly for door knocking, car horns, and dog barking.

Manual inspection of three incorrectly classified recordings provided initial observations about the sounds and their characteristics.

This analysis establishes areas for further investigation and provides direction for improving AWARE's environmental sound classification algorithm.
