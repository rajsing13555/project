# Parcel label recognition

**Machine Learning** · Image classification · Robustness testing

How does sensor noise affect an automated digit reader?

## Method and assumptions

Train an RBF support vector machine and logistic regression on clean handwritten digits. Add identical Gaussian noise to the same stratified test images at every level. Clip intensity to the original 0–16 range.

## Results

The SVM recognizes 99.1% of clean test digits, falling to 64.3% at the highest noise level. The simpler linear model edges ahead at that extreme.

| Noise standard deviation (intensity units) | SVM accuracy (%) | Linear accuracy (%) | SVM macro F1 (%) |
| --- | --- | --- | --- |
| 0 | 99.074 | 96.667 | 99.069 |
| 1 | 98.704 | 96.481 | 98.693 |
| 2 | 98.333 | 95.185 | 98.316 |
| 3 | 96.296 | 93.333 | 96.272 |
| 4 | 92.778 | 88.704 | 92.753 |
| 5 | 87.222 | 84.074 | 87.336 |
| 6 | 80.0 | 79.074 | 80.032 |
| 7 | 72.593 | 72.407 | 72.745 |
| 8 | 64.259 | 66.111 | 64.188 |

## Decision rule

Measure failure under realistic blur and rescan low-quality labels before dispatch. Compare multiple digits together before reading full parcel identifiers.

## Limitations

Uses scikit-learn’s bundled UCI Optical Recognition of Handwritten Digits sample. Handwritten digits are a proxy for parcel labels. Noise is in intensity units, not image dimensions.

## Reproduce

From the decision-lab directory after installing [dependencies](../../requirements.txt), run

    python lab.py vision

[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)
