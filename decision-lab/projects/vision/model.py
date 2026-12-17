"""How does sensor noise affect an automated digit reader?"""
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC


def run(levels):
    images, labels = load_digits(return_X_y=True)
    train, test, y, truth = train_test_split(images, labels, test_size=.3,
                                             stratify=labels, random_state=42)
    svm = SVC(C=4).fit(train/16, y)
    linear = LogisticRegression(max_iter=1000).fit(train/16, y)
    noise = np.random.default_rng(17).normal(size=test.shape)
    for sd in levels:
        degraded = np.clip(test + noise*sd, 0, 16)/16
        pred = svm.predict(degraded)
        assert pred.shape == truth.shape
        yield (100*np.mean(pred == truth), 100*linear.score(degraded, truth),
               100*f1_score(truth, pred, average='macro'))
