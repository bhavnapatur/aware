# AWARE Misclassification Analysis

## 1. Experiment Overview

**Experiment:** YAMNet + SVM Baseline  
**Dataset:** ESC-50  
**Total recordings evaluated:** 240  
**Correct predictions:** 201  
**Incorrect predictions:** 39  
**Overall accuracy:** 83.75%

## 2. Objective

The purpose of this analysis was to look more closely at the recordings that the AWARE sound classification model misclassified.

I wanted to identify patterns in the model's mistakes, understand which sounds were being confused with each other, and find areas that could be improved in future experiments.

## 3. Main Misclassification Pattern

The biggest pattern I noticed was that the model frequently predicted glass breaking when the actual recording belonged to a different sound category.

The confusion matrix showed the following results:

| Actual sound | Incorrectly predicted as glass breaking |
|---|---:|
| Car horn | 9 |
| Dog barking | 8 |
| Door knocking | 14 |
| **Total** | **31** |

These 31 predictions made up approximately 79.5% of all 39 incorrect predictions.

Glass breaking had a recall of 0.97 but a precision of only 0.56. This means the model correctly identified most of the actual glass-breaking recordings, but it also labeled many other sounds as glass breaking when they were not.

## 4. Audio Inspection

I selected three incorrectly classified recordings and listened to them to get a better idea of why the model might have made these mistakes.

### Recording 1: Dog Barking

- **Filename:** `1-100032-A-0.wav`
- **Actual category:** Dog barking
- **Predicted category:** Glass breaking
- **What I heard:** A high-pitched dog barking sound.
- **Possible reason for misclassification:** The sharp, high-pitched sound of the barking may have made it harder for the model to distinguish it from glass breaking.

### Recording 2: Door Knocking

- **Filename:** `1-103995-A-30.wav`
- **Actual category:** Door knocking
- **Predicted category:** Glass breaking
- **What I heard:** A knocking sound on what sounded like a different type of wood.
- **Possible reason for misclassification:** The difference in the wood and the sharp impact of the knocks may have made this recording harder to distinguish from glass-breaking sounds.

### Recording 3: Car Horn

- **Filename:** `1-17124-A-43.wav`
- **Actual category:** Car horn
- **Predicted category:** Glass breaking
- **What I heard:** A loud car horn with an unusual, almost distorted or strained sound.
- **Possible reason for misclassification:** Its unusual sound quality and loudness may have contributed to the model confusing it with glass breaking.

## 5. Initial Findings

After listening to the three recordings, I noticed a few characteristics that may have contributed to the classification errors:

- The dog recording contained high-pitched barking.
- The door-knocking recording had a distinct wooden impact sound.
- The car horn recording sounded unusually loud and strained.

These observations suggest that pitch, impact sounds, and differences in sound quality may be worth investigating in future experiments.

However, I only inspected three recordings, so I cannot use these examples to determine the exact cause of all the classification errors.

## 6. Potential Improvements

Based on these results, there are a few things I could explore in future experiments:

1. Test different SVM hyperparameters to see whether they improve classification performance.
2. Experiment with audio preprocessing techniques that may help separate sounds with similar characteristics.
3. Add more training recordings to increase the variety of sounds in the dataset.
4. Compare the current YAMNet + SVM model with a custom CNN trained using mel-spectrograms.
5. Take a closer look at false positives and false negatives for each sound category.

These are possible improvements that have not yet been tested, so their effectiveness is still unknown.

## 7. Conclusion

The initial YAMNet + SVM classifier achieved 83.75% accuracy across six environmental sound categories.

The analysis showed that glass breaking was frequently overpredicted, especially for recordings of door knocking, car horns, and dog barking.

Listening to three misclassified recordings gave me a better understanding of some of the sounds the model struggled with and what might have contributed to those mistakes.

This analysis gives me a starting point for future improvements to AWARE's environmental sound classification algorithm.