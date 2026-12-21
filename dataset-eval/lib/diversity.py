"""Variety of the writing style of a set of emails.

The Vendi Score is the effective number of distinct items of a set. Given a
positive semidefinite similarity matrix K with unit diagonal over N items, it is the
exponential of the Shannon entropy of the eigenvalues of K / N. It is 1 when all
items are alike and N when no two items are similar. Higher is more varied.

The similarity is the cosine of the style features of ``realism.features``, a linear
kernel of L2-normalized vectors, which is positive semidefinite with unit diagonal.
The style encoder represents how a text is written independent of its topic, so the
score measures the variety of the writing style and never compares content.

The score grows with the number of items, so every set is scored on random samples
of one fixed size, and the mean over several draws is reported. This makes the
scenarios, the dataset as a whole, and the human references comparable.
"""

import hashlib

import numpy as np


def vendi_score(features):
    """Vendi Score of a feature matrix, one row per item, on the cosine kernel."""
    X = np.asarray(features, dtype=np.float64)
    n = len(X)
    if n == 0:
        return float("nan")
    if n == 1:
        return 1.0
    norm = np.linalg.norm(X, axis=1, keepdims=True)
    norm[norm == 0] = 1.0
    X = X / norm
    eig = np.linalg.eigvalsh(X @ X.T / n)
    eig = eig[eig > 1e-12]
    return float(np.exp(-np.sum(eig * np.log(eig))))


def sampled_vendi(features, key, n, draws=20, seed=25):
    """Vendi Score of ``draws`` random samples of ``n`` rows, drawn without replacement.

    Each draw uses a generator keyed by ``key`` and the number of the draw, so the
    score of one set does not move when another set is added. Returns the list of
    scores, one per draw. A set with fewer than ``n`` rows raises an error, because
    its score would not be comparable with the others.
    """
    X = np.asarray(features)
    if len(X) < n:
        raise ValueError(f"{key}: {len(X)} items, fewer than the sample size {n}")
    scores = []
    for i in range(draws):
        rng = np.random.default_rng(int(hashlib.sha1(f"{seed}:{key}:{i}".encode("utf-8")).hexdigest()[:12], 16))
        scores.append(vendi_score(X[rng.choice(len(X), n, replace=False)]))
    return scores
