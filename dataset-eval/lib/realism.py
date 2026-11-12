"""Realism of the generated emails against human reference corpora.

Realism asks how close the generated emails are to human-written ones. The dataset
is compared with each human reference built in ``references``, an Enron slice of
authored single messages and a slice of single emails from the opioid and JUUL
collections of the UCSF Industry Documents Library. Every corpus is in the layout of
the dataset, three header lines (To, From, Subject) followed by the body, so the
comparison is between whole emails of one shape. The two references are also
compared with each other. Two real organizations differ as well, so the Enron
versus IDL score is the scale against which the distance of the dataset is read.

The features come from RoBERTa-large, mean pooled over the first 512 tokens. It is
an encoder outside the GPT family, which matters because the emails are generated
by a GPT model, and its pretraining text predates model-generated text at scale.
The MAUVE authors validated it as an alternative to the gpt2 featuriser. A content
independent style encoder and a semantic sentence encoder repeat the comparison.

    MAUVE            a distribution-level comparison of two corpora, higher is a
                     smaller gap.
    alpha-precision  the sample-level fraction of one corpus that falls in the
                     region holding the most typical alpha share of a reference.
    UMAP map         a two-dimensional picture of the three corpora in the feature
                     space, qualitative only.

The sentence-transformer embedder at the top of the module backs the Vendi kernel
of the diversity evaluation and is not used for realism.
"""

import hashlib
import json
import os

# faiss (used by mauve) and torch (used by the embedder) both ship an OpenMP
# runtime. On macOS loading both aborts the process unless duplicate OpenMP
# libraries are allowed. Set this before either is imported.
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")

import numpy as np
import pandas as pd

from . import constants as C
from .references import body_of

_EMBEDDER = None
_EMBED_CACHE = {}


# --- shared embedder (diversity) ------------------------------------------------

def get_embedder(model_name="all-MiniLM-L6-v2"):
    """Load the sentence-transformer model once and reuse it."""
    global _EMBEDDER
    if _EMBEDDER is None:
        from sentence_transformers import SentenceTransformer

        _EMBEDDER = SentenceTransformer(model_name)
    return _EMBEDDER


def embedder_available():
    """True when the sentence-transformer model can be loaded.

    Loading needs the package installed and, on first use, a model download. A
    notebook can call this to choose the embedding kernel or fall back to TF-IDF.
    """
    try:
        get_embedder()
        return True
    except Exception:
        return False


def embed(texts, batch_size=64):
    """Embed a list of texts into a (N, dim) float array.

    Results are cached per text so the same email is not re-embedded when diversity
    is computed under several groupings.
    """
    model = get_embedder()
    texts = list(texts)
    todo = [t for t in texts if t not in _EMBED_CACHE]
    if todo:
        vectors = model.encode(todo, batch_size=batch_size, show_progress_bar=False, convert_to_numpy=True)
        for text, vector in zip(todo, vectors):
            _EMBED_CACHE[text] = vector
    return np.asarray([_EMBED_CACHE[t] for t in texts])


# --- MAUVE ----------------------------------------------------------------------

# MAUVE clusters features with faiss, whose OpenMP runtime aborts the process when
# torch has already loaded its own OpenMP in the same interpreter. The abort is
# load-order dependent and not reliably fixed by setting the env var after torch is
# imported. To stay robust inside a notebook, the faiss step runs in a fresh
# subprocess that loads only faiss with the env set from the start.
_MAUVE_CHILD = r'''
import sys, json, os
import numpy as np
import mauve
work = sys.argv[1]
num_buckets = sys.argv[2]
seed = int(sys.argv[3])
nb = num_buckets if num_buckets == "auto" else int(num_buckets)
p = np.load(os.path.join(work, "p.npy"))
q = np.load(os.path.join(work, "q.npy"))
out = mauve.compute_mauve(p_features=p, q_features=q, num_buckets=nb,
                          mauve_scaling_factor=5, verbose=False, device_id=-1, seed=seed)
json.dump({"mauve": float(out.mauve),
           "frontier_integral": float(getattr(out, "frontier_integral", float("nan"))),
           "divergence_curve": np.asarray(out.divergence_curve).tolist()},
          open(os.path.join(work, "result.json"), "w"))
'''


def mauve_from_features(fa, fb, num_buckets="auto", seed=25):
    """MAUVE between two precomputed feature arrays, the faiss step in a subprocess.

    Featurisation uses torch and the faiss clustering uses its own OpenMP runtime,
    which abort together on macOS, so the clustering runs in a fresh subprocess.
    """
    import subprocess, sys, tempfile, shutil
    work = tempfile.mkdtemp(prefix="mauve_")
    try:
        np.save(os.path.join(work, "p.npy"), np.asarray(fa, dtype=np.float32))
        np.save(os.path.join(work, "q.npy"), np.asarray(fb, dtype=np.float32))
        env = {**os.environ, "KMP_DUPLICATE_LIB_OK": "TRUE", "OMP_NUM_THREADS": "1"}
        proc = subprocess.run([sys.executable, "-c", _MAUVE_CHILD, work, str(num_buckets), str(seed)],
                              env=env, capture_output=True, text=True)
        res = os.path.join(work, "result.json")
        if proc.returncode != 0 or not os.path.isfile(res):
            raise RuntimeError("MAUVE child failed: " + proc.stderr[-400:])
        return json.load(open(res))["mauve"]
    finally:
        shutil.rmtree(work, ignore_errors=True)


# --- alpha-precision ----------------------------------------------------------

def alpha_precision(gen_emb, ref_emb, alphas=None):
    """Sample-level alpha-precision over a grid of alpha values.

    S_alpha is the ball around the centroid of the real embeddings whose radius is
    the alpha-quantile of real distances, so it holds the most typical alpha share
    of real emails. Returns a frame with columns alpha and precision, where
    precision is the fraction of generated embeddings inside S_alpha.
    """
    if alphas is None:
        alphas = np.linspace(0.05, 0.95, 19)
    center = ref_emb.mean(axis=0)
    ref_d = np.linalg.norm(ref_emb - center, axis=1)
    gen_d = np.linalg.norm(gen_emb - center, axis=1)
    rows = []
    for a in alphas:
        radius = np.quantile(ref_d, a)
        rows.append({"alpha": float(a), "precision": float(np.mean(gen_d <= radius))})
    return pd.DataFrame(rows)


# --- features ---------------------------------------------------------------------

REALISM_REFS_DIR = os.path.join(C.DATASET_EVAL_DIR, "data", "realism_refs")
# Feature models for realism, none of them from the GPT family. ``mean`` pools the
# final hidden states of a plain encoder over the non-padding tokens, ``sentence``
# uses the pooling that a sentence-transformers model was trained with.
FEATURIZERS = {
    "RoBERTa-large": {"kind": "mean", "hub": "FacebookAI/roberta-large", "max_tokens": 512},
    "Style": {"kind": "sentence", "hub": "AnnaWegmann/Style-Embedding", "max_tokens": 512},
    "MPNet": {"kind": "sentence", "hub": "sentence-transformers/all-mpnet-base-v2", "max_tokens": 384},
}
REALISM_FEATURIZER = "RoBERTa-large"
ALT_FEATURIZERS = ("Style", "MPNet")
MAUVE_KWARGS = dict(num_buckets="auto", mauve_scaling_factor=5, seed=25)
OURS = "Ours"  # corpus label of the evaluated dataset in every realism output
LENGTH_WINDOW_PCT = (1, 99)  # percentiles of the dataset body length that bound the references

_FEAT_MODELS = {}
_FEAT_STORES = {}


def _feat_store_path(name):
    spec = FEATURIZERS[name]
    return os.path.join(REALISM_REFS_DIR, "feat_cache", f"{spec['hub'].replace('/', '_')}_{spec['max_tokens']}.npz")


def _texthash(t):
    return hashlib.sha1(t.encode("utf-8")).hexdigest()[:12]


def _load_featurizer(name):
    """An encode function for a batch of texts with the named feature model."""
    import torch
    spec = FEATURIZERS[name]
    device = "mps" if torch.backends.mps.is_available() else ("cuda" if torch.cuda.is_available() else "cpu")
    if spec["kind"] == "sentence":
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer(spec["hub"], device=device)
        model.max_seq_length = spec["max_tokens"]
        return lambda batch: model.encode(batch, batch_size=16, convert_to_numpy=True, show_progress_bar=False)
    from transformers import AutoModel, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(spec["hub"])
    net = AutoModel.from_pretrained(spec["hub"]).to(torch.device(device)).eval()

    def encode(batch):
        enc = tok(batch, padding=True, truncation=True, max_length=spec["max_tokens"], return_tensors="pt").to(device)
        with torch.no_grad():
            hidden = net(**enc).last_hidden_state
        mask = enc["attention_mask"].unsqueeze(-1).to(hidden.dtype)
        return ((hidden * mask).sum(1) / mask.sum(1)).cpu().numpy()
    return encode


def features(texts, featurizer=REALISM_FEATURIZER, batch_size=16):
    """Featurise texts with one of ``FEATURIZERS``, cached per text.

    The model runs on MPS or CUDA when available. The cache is kept per model and
    token limit and written after every chunk, and the MPS cache is released between
    batches, which keeps long inputs within accelerator memory.
    """
    os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")
    import torch
    if featurizer not in _FEAT_STORES:
        path = _feat_store_path(featurizer)
        _FEAT_STORES[featurizer] = {}
        if os.path.exists(path):
            z = np.load(path)
            _FEAT_STORES[featurizer] = {k: z[k] for k in z.files}
    store = _FEAT_STORES[featurizer]
    todo = [t for t in dict.fromkeys(texts) if _texthash(t) not in store]
    if todo:
        if featurizer not in _FEAT_MODELS:
            _FEAT_MODELS[featurizer] = _load_featurizer(featurizer)
        encode = _FEAT_MODELS[featurizer]
        os.makedirs(os.path.dirname(_feat_store_path(featurizer)), exist_ok=True)
        for i in range(0, len(todo), 1024):
            for j in range(i, min(i + 1024, len(todo)), batch_size):
                batch = todo[j:j + batch_size]
                for t, v in zip(batch, np.asarray(encode(batch), dtype=np.float32)):
                    store[_texthash(t)] = v
                if torch.backends.mps.is_available():
                    torch.mps.empty_cache()
            np.savez_compressed(_feat_store_path(featurizer), **store)
    return np.stack([store[_texthash(t)] for t in texts])


# --- realism against the human references -----------------------------------------

def body_words(texts):
    """Body word count of emails in the dataset layout."""
    return np.array([len(body_of(t).split()) for t in texts])


def length_window(texts, low=LENGTH_WINDOW_PCT[0], high=LENGTH_WINDOW_PCT[1]):
    """Body word range that holds the central emails of the dataset, percentiles low to high."""
    w = body_words(texts)
    return int(np.percentile(w, low)), int(np.percentile(w, high))


def sample_index(n_rows, key, n, seed=25):
    """Row indices of an equal-size sample, drawn with a generator keyed by ``key``.

    Keying by the corpus name gives every comparison that involves a corpus the same
    sample of it, and a score does not move when another comparison is added. All
    rows are kept when there are at most ``n``.
    """
    if n_rows <= n:
        return np.arange(n_rows)
    rng = np.random.default_rng(int(hashlib.sha1(f"{seed}:{key}".encode("utf-8")).hexdigest()[:12], 16))
    return rng.choice(n_rows, n, replace=False)


def sample(X, key, n, seed=25):
    """The rows of ``X`` that ``sample_index`` selects."""
    return X[sample_index(len(X), key, n, seed)]


def mauve_floor(n=1000, dim=64, seed=25):
    """MAUVE of two corpora that share no quantization cluster, the lowest score MAUVE reaches.

    Two far apart Gaussian clouds stand in for such corpora. With the default scaling
    constant the floor lies near 0.004, and a score close to it means that the two
    corpora share almost no cluster.
    """
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n, dim)).astype(np.float32)
    b = (rng.normal(size=(n, dim)) + 1000.0).astype(np.float32)
    return float(mauve_from_features(a, b, seed=MAUVE_KWARGS["seed"]))


def pair_label(a, b):
    return f"{a} vs {b}"


def compute_realism(df, references, N=1000, cache_path=None,
                    sensitivity_N=(500, 2000), sensitivity_buckets=(50, 200)):
    """MAUVE and alpha-precision of the dataset and the references against each other.

    ``df`` is the per-email frame of the dataset, ``references`` maps a reference
    name to its frame from ``references.load_references``. The references are cut
    to the body length window of the dataset, so no corpus contributes emails far
    shorter or longer than any the dataset holds. Every comparison draws an equal
    sample per side with ``sample``. The pairs are the dataset against each reference
    and the two references against each other. Computed are the MAUVE of every pair,
    of each scenario against each reference with the reference pair on the same
    samples, alpha-precision of the dataset and of the other reference in the region of each
    reference, and a robustness check that repeats the pair MAUVE on the other
    feature models and at other sample sizes and cluster counts. Cached to
    ``cache_path`` as JSON, delete the cache to recompute.
    """
    if cache_path and os.path.isfile(cache_path):
        return json.load(open(cache_path))
    ours_texts = df["email_text"].tolist()
    lo, hi = length_window(ours_texts)
    texts = {OURS: ours_texts}
    for name, frame in references.items():
        kept = frame[(frame["body_words"] >= lo) & (frame["body_words"] <= hi)]
        texts[name] = kept["text"].tolist()
    refs = [name for name in texts if name != OURS]
    pairs = [(OURS, r) for r in refs] + [(a, b) for i, a in enumerate(refs) for b in refs[i + 1:]]
    F = {name: features(t) for name, t in texts.items()}

    def mv(a, b, num_buckets=MAUVE_KWARGS["num_buckets"]):
        return float(mauve_from_features(a, b, num_buckets=num_buckets, seed=MAUVE_KWARGS["seed"]))

    overall = {pair_label(a, b): mv(sample(F[a], a, N), sample(F[b], b, N)) for a, b in pairs}

    # per scenario, one fixed reference sample per corpus shared by every scenario,
    # and the reference pair on exactly these samples
    scen_idx = {s: np.flatnonzero(df["scenario"].to_numpy() == s) for s in C.SCENARIOS}
    n_scen = min(min(len(ix) for ix in scen_idx.values()), min(len(F[r]) for r in refs))
    ref_scen = {r: sample(F[r], f"scen:{r}", n_scen) for r in refs}
    scenario = [{"scenario": s, "reference": r, "n": int(n_scen),
                 "mauve": mv(sample(F[OURS][ix], f"scen:{s}", n_scen), ref_scen[r])}
                for r in refs for s, ix in scen_idx.items()]
    scenario_pairs = {pair_label(a, b): mv(ref_scen[a], ref_scen[b]) for a, b in pairs if a != OURS}

    # alpha-precision in the region of each reference, which the whole reference
    # defines, for the dataset and for every other reference
    alpha = {r: {"n_ref": int(len(F[r])),
                 "curves": {c: alpha_precision(sample(F[c], c, N), F[r]).to_dict("records") for c in texts if c != r},
                 "n_sample": {c: int(len(sample(F[c], c, N))) for c in texts if c != r}} for r in refs}

    # robustness of the pair MAUVE, same samples on other feature models, and other
    # sample sizes and cluster counts on the default features
    G = {alt: {name: features(t, alt) for name, t in texts.items()} for alt in ALT_FEATURIZERS}
    sensitivity = {}
    for a, b in pairs:
        row = {"default": overall[pair_label(a, b)]}
        for alt in ALT_FEATURIZERS:
            row[alt] = mv(sample(G[alt][a], a, N), sample(G[alt][b], b, N))
        for n_s in sensitivity_N:
            row[f"N={n_s}"] = mv(sample(F[a], a, n_s), sample(F[b], b, n_s))
        for nb in sensitivity_buckets:
            row[f"buckets={nb}"] = mv(sample(F[a], a, N), sample(F[b], b, N), num_buckets=nb)
        sensitivity[pair_label(a, b)] = row

    res = {"featurizer": REALISM_FEATURIZER, "hub": FEATURIZERS[REALISM_FEATURIZER]["hub"],
           "max_text_tokens": FEATURIZERS[REALISM_FEATURIZER]["max_tokens"], "N": N,
           "references": refs, "pairs": [list(p) for p in pairs],
           "sizes": {name: len(t) for name, t in texts.items()},
           "length_window": [lo, hi], "overall": overall,
           "scenario": scenario, "scenario_pairs": scenario_pairs, "scenario_n": int(n_scen),
           "alpha": alpha,
           "sensitivity": {"featurizers": list(ALT_FEATURIZERS), "N": list(sensitivity_N),
                           "buckets": list(sensitivity_buckets), "by_pair": sensitivity}}
    if cache_path:
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        json.dump(res, open(cache_path, "w"), indent=1)
    return res


def compute_presentation(df, references, featurizers=(REALISM_FEATURIZER, "Style"), cache_path=None):
    """MAUVE of every length tier and formatting condition of the dataset against each reference.

    Each length tier is compared with the reference emails inside its own body length
    range, the ``LENGTH_WINDOW_PCT`` percentiles of the tier in the dataset, so short
    generated emails meet short human ones. The clean and the messy emails of a tier
    share one reference sample, and the reference pair is scored on exactly these
    samples. Every comparison holds the same number of emails per side, the size of
    the smallest group, and the samples are identical under every feature model.
    Cached to ``cache_path`` as JSON, delete the cache to recompute.
    """
    if cache_path and os.path.isfile(cache_path):
        return json.load(open(cache_path))
    ours_texts = df["email_text"].tolist()
    lo, hi = length_window(ours_texts)
    words = body_words(ours_texts)
    kept = {r: f[(f["body_words"] >= lo) & (f["body_words"] <= hi)] for r, f in references.items()}
    refs = list(kept)
    length, chaos = df["length"].astype(str).to_numpy(), df["chaos"].astype(str).to_numpy()
    tiers = [t for t in C.LENGTH_ORDER if (length == t).any()]
    bands = {t: [int(v) for v in np.percentile(words[length == t], LENGTH_WINDOW_PCT)] for t in tiers}
    groups = {(t, c): np.flatnonzero((length == t) & (chaos == c)) for t in tiers for c in C.CHAOS_ORDER}
    in_band = {(t, r): np.flatnonzero(kept[r]["body_words"].between(*bands[t]).to_numpy()) for t in tiers for r in refs}
    n = int(min(min(len(ix) for ix in groups.values()), min(len(ix) for ix in in_band.values())))

    def mv(a, b):
        return float(mauve_from_features(a, b, num_buckets=MAUVE_KWARGS["num_buckets"], seed=MAUVE_KWARGS["seed"]))

    rows, pair_rows = [], []
    for fz in featurizers:
        FO = features(ours_texts, fz)
        FR = {r: features(kept[r]["text"].tolist(), fz) for r in refs}
        for t in tiers:
            ref_s = {r: sample(FR[r][in_band[(t, r)]], f"len:{t}:{r}", n) for r in refs}
            for c in C.CHAOS_ORDER:
                gen = sample(FO[groups[(t, c)]], f"len:{t}:{c}", n)
                rows += [{"featurizer": fz, "length": t, "chaos": c, "reference": r, "mauve": mv(gen, ref_s[r])} for r in refs]
            pair_rows += [{"featurizer": fz, "length": t, "pair": pair_label(a, b), "mauve": mv(ref_s[a], ref_s[b])}
                          for i, a in enumerate(refs) for b in refs[i + 1:]]
    res = {"N": n, "featurizers": list(featurizers), "references": refs, "lengths": tiers, "bands": bands,
           "groups": rows, "pairs": pair_rows}
    if cache_path:
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        json.dump(res, open(cache_path, "w"), indent=1)
    return res


def umap_map(features_by_corpus, n=1000, seed=25, n_neighbors=15, min_dist=0.1):
    """Two-dimensional UMAP coordinates of an equal sample of every corpus.

    Each corpus contributes the same sample that ``compute_realism`` uses for it, so
    the map shows the emails the MAUVE scores compare. UMAP runs on the cosine
    distance between the feature vectors. The map keeps local neighbourhoods but
    not global distances and is a qualitative picture only. Returns a frame with the
    columns x, y, corpus, and row, the position of the email in its corpus.
    """
    import umap

    names = list(features_by_corpus)
    rows = {c: sample_index(len(features_by_corpus[c]), c, n, seed) for c in names}
    X = np.vstack([np.asarray(features_by_corpus[c])[rows[c]] for c in names])
    xy = umap.UMAP(n_neighbors=n_neighbors, min_dist=min_dist, metric="cosine", random_state=seed).fit_transform(X)
    labels = np.concatenate([[c] * len(rows[c]) for c in names])
    return pd.DataFrame({"x": xy[:, 0], "y": xy[:, 1], "corpus": labels, "row": np.concatenate([rows[c] for c in names])})
