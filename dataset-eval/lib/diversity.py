"""Variety of the renderings.

Three established measures of how varied the several emails of one ground-truth
object are.

    Distinct-n   unique n-grams divided by all n-grams. Higher is more varied.
    Self-BLEU    each email scored as a hypothesis against the others as
                 references, averaged. Lower is more varied.
    Vendi Score  effective number of distinct renderings, the exponential of the
                 Shannon entropy of the eigenvalues of a unit-diagonal similarity
                 matrix divided by N. Higher is more varied.

Self-BLEU uses sacrebleu. The Vendi similarity matrix uses sentence-transformer
embeddings by default (a linear kernel of L2-normalized vectors, which is positive
semidefinite with unit diagonal) and can fall back to a TF-IDF cosine kernel.
"""

import numpy as np
import pandas as pd

from .text_metrics import tokenize, ngrams


# --- Distinct-n ---------------------------------------------------------------

def distinct_n(texts, n):
    """Ratio of unique n-grams to all n-grams across a list of texts."""
    pool = []
    for text in texts:
        pool.extend(ngrams(tokenize(text), n))
    if not pool:
        return float("nan")
    return len(set(pool)) / len(pool)


# --- Self-BLEU ----------------------------------------------------------------

def self_bleu(texts):
    """Mean sentence BLEU of each text against the remaining texts as references.

    Returns a value on the 0 to 100 sacrebleu scale. NaN when fewer than two texts
    are available, since diversity is undefined for a single rendering.
    """
    import sacrebleu

    if len(texts) < 2:
        return float("nan")
    scores = []
    for i, hyp in enumerate(texts):
        refs = [t for j, t in enumerate(texts) if j != i]
        scores.append(sacrebleu.sentence_bleu(hyp, refs).score)
    return float(np.mean(scores))


# --- Vendi Score --------------------------------------------------------------

def _embedding_kernel(texts):
    from .realism import embed

    emb = embed(texts)
    norm = np.linalg.norm(emb, axis=1, keepdims=True)
    norm[norm == 0] = 1.0
    emb = emb / norm
    return emb @ emb.T


def _tfidf_kernel(texts):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    matrix = TfidfVectorizer().fit_transform(texts)
    return cosine_similarity(matrix)


def vendi_score(texts, kernel="embedding"):
    """Effective number of distinct renderings via the Vendi Score.

    ``kernel`` is "embedding" (sentence-transformer cosine) or "tfidf".
    """
    n = len(texts)
    if n == 0:
        return float("nan")
    if n == 1:
        return 1.0
    matrix = _embedding_kernel(texts) if kernel == "embedding" else _tfidf_kernel(texts)
    eig = np.linalg.eigvalsh(matrix / n)
    eig = eig[eig > 1e-12]
    entropy = -np.sum(eig * np.log(eig))
    return float(np.exp(entropy))


# --- aggregation helpers ------------------------------------------------------

def diversity_groups(df, keys, kernel="embedding", min_items=2):
    """Self-BLEU and Vendi for each group defined by ``keys``.

    Groups the per-case frame by the given columns and computes the two within
    group variety measures over the emails of each group. Groups with fewer than
    ``min_items`` emails are skipped because variety is undefined for them. Returns
    one row per group with the key columns, n_items, self_bleu, and vendi.

    With keys = ["scenario", "object_key"] each group is the renderings of one
    ground-truth object, which is the reported definition. With keys = ["scenario",
    "flavour"] each group is the emails produced under one presentation style for a
    scenario, which measures how varied a flavour is across objects.
    """
    rows = []
    for group_key, group in df.groupby(keys, observed=True):
        texts = group["email_text"].tolist()
        if len(texts) < min_items:
            continue
        record = dict(zip(keys, group_key if isinstance(group_key, tuple) else (group_key,)))
        record["n_items"] = len(texts)
        record["self_bleu"] = self_bleu(texts)
        record["vendi"] = vendi_score(texts, kernel=kernel)
        rows.append(record)
    return pd.DataFrame(rows)


def diversity_per_object(df, kernel="embedding", min_renderings=2):
    """Self-BLEU and Vendi for each ground-truth object across its renderings.

    Convenience wrapper over ``diversity_groups`` with the object grouping. Includes
    scenario and object_key, pooling whatever levels are in ``df`` (load a single
    level if you want a single dataset).
    """
    keys = ["scenario", "object_key"]
    out = diversity_groups(df, keys, kernel=kernel, min_items=min_renderings)
    return out.rename(columns={"n_items": "n_renderings"})


def distinct_groups(df, keys, ns=(1, 2, 3)):
    """Distinct-n pooled over the emails of each group defined by ``keys``.

    Returns a long frame with the key columns, n, and distinct. Use keys =
    ["scenario"] for the per-scenario view or keys = ["flavour"] for the per-flavour
    view pooled across scenarios.
    """
    rows = []
    for group_key, group in df.groupby(keys, observed=True):
        texts = group["email_text"].tolist()
        record = dict(zip(keys, group_key if isinstance(group_key, tuple) else (group_key,)))
        for n in ns:
            rows.append({**record, "n": n, "distinct": distinct_n(texts, n)})
    return pd.DataFrame(rows)


def distinct_per_scenario(df, ns=(1, 2, 3)):
    """Distinct-n pooled over all emails of each scenario."""
    return distinct_groups(df, ["scenario"], ns=ns)
