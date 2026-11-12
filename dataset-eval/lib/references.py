"""Human reference corpora for the realism evaluation, in the layout of the dataset.

Every email of the dataset starts with exactly three header lines followed by the
body, greeting and sign-off included::

    To: hr@northforgeanalytics.com
    From: aisha.khan@northforgeanalytics.com
    Subject: Sick leave notification for 05.07.2026 to 07.07.2026
    Hello HR team, ...

The human references are rendered into the same layout from their own header
metadata, so the comparison is between whole emails of one shape rather than
between bodies stripped of everything around them. Two references are built.

    Enron   authored single messages from the sent folders of the Enron corpus
            (``corbt/enron-emails`` on the Hugging Face Hub, which keeps the headers).
    IDL     single emails of two industries from the public Solr index of the UCSF
            Industry Documents Library, balanced by industry. Half come from the
            opioid collections (Insys, Mallinckrodt, Endo, Teva), disclosed in
            litigation and bankruptcy proceedings, the other half from the JUUL Labs
            collection of the tobacco industry, disclosed under a consent judgment
            with North Carolina. Only public born-digital records of one page are
            read, which exist in volume only in these collections.

Both pass the same single-message rules. The subject is no reply, forward, receipt,
or calendar answer, the body holds no quoted history, no forwarded block, and no
second header block, there are one to ``MAX_RECIPIENTS`` recipients, and bulletin or
list traffic is dropped. Litigation artefacts such as Bates stamps, protective-order
banners, production stamps, redaction tokens, image placeholders, and legal
disclaimers are removed or lead to rejection, also where the OCR has garbled them. The text stays local under ``data/refs/`` (the IDL text may not
be redistributed), and the ids of the kept emails are written next to the realism
results so the corpora can be rebuilt.
"""

import json
import os
import re
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

from . import constants as C

REFS_DIR = os.path.join(C.DATASET_EVAL_DIR, "data", "refs")
IDS_DIR = os.path.join(C.DATASET_EVAL_DIR, "data", "realism_refs")
ENRON_CSV = os.path.join(REFS_DIR, "enron_single.csv")
IDL_CSV = os.path.join(REFS_DIR, "idl_single.csv")

ENRON_HF = "corbt/enron-emails"
ENRON_SENT_FOLDERS = {"sent", "_sent_mail", "sent_items"}

IDL_SOLR = "https://solr.idl.ucsf.edu/solr/ltdl3/select"
# born-digital emails, held as native Outlook messages or native email
IDL_QUERY = 'type:"email" AND availability:public AND pages:1 AND originalformat:(MSG OR "email")'
# industry -> its collections. Born-digital email exists in volume only in these
# collections, the email of the other industries is scanned paper.
IDL_INDUSTRIES = {
    "Opioids": {"insys": "Insys", "mnk": "Mallinckrodt", "endo": "Endo", "teva": "Teva"},
    "Tobacco": {"juul": "JUUL"},
}
IDL_MAX_START = 10000  # the index refuses requests that page beyond this offset

MAX_RECIPIENTS = 5
PER_CORPUS = 4000  # kept emails per reference, split evenly over the IDL industries and then their companies
BUILD_WORDS = (10, 600)  # loose body length window at build time, the tight one comes from the dataset

_REPLY_SUBJECT = re.compile(
    r"^\s*(re|fw|fwd|aw|wg|read|accepted|declined|tentative|automatic reply|out of office|undeliverable)\b\s*:?",
    re.I)
_CALENDAR_SUBJECT = re.compile(
    r"^\s*(updated |new )?invitation\s*:|^\s*(canceled|cancelled)( event)?\s*:|(conflict|error) updating .{0,20}calendar",
    re.I)
_CHAIN = re.compile(
    r"-{2,}\s*original message|-{3,}\s*forwarded by|begin forwarded message|^\s*(from|sent)\s*:|"
    r"^\s*on .{0,120}wrote:\s*$|^\s*>", re.I | re.M)
_BULLETIN = re.compile(
    r"unsubscribe|do not reply|automated|listserv|mailing list|calendar (reminder|notification)|out of office|"
    r"click here|view (it )?in your browser|manage (your )?(subscription|notifications)|to stop receiving these emails|"
    r"a conflict occurred|this message was sent by atlassian", re.I)
_REDACTED = re.compile(r"redact|\bUCSF\b|x{5,}@", re.I)  # the archive replaces redacted phone numbers with UCSF
_AUTOMATED_SENDER = re.compile(r"no-?reply|do_?not_?reply|do-not-reply|mailer-daemon|postmaster|notification|notify|alert|"
                               r"system|profile@|updates@|newsletter|bounce|atlassian|jira@|confluence@|datatransfer@|"
                               r"reporting@|^reply-|^info@|^support@", re.I)
_DATE_SUBJECT = re.compile(r"^\s*\d{1,2}/\d{1,2}/\d{2,4}(\s+\d{1,2}:\d{2}(:\d{2})?\s*(am|pm)?)?\s*$", re.I)
_HEADER_LINE = re.compile(
    r"^\s*(email message|from|sent|date|to|cc|bcc|subject|attachments|importance|inline-images)\s*:?\s*$|"
    r"^\s*(from|sent|date|to|cc|bcc|subject|attachments|importance|inline-images)\s*:", re.I)
_ADDRESS_LINE = re.compile(r"@|</?O=|/CN=|^\s*<|>\s*,?\s*$|;\s*$")
_FILE_NAME = re.compile(r"\.(xlsx?|docx?|pptx?|pdf|msg|png|jpe?g|gif|zip|csv|txt|ics)\b", re.I)
_BATES = re.compile(r"^\s*[A-Z]{2,}([ _-][A-Z0-9]+)*[ _-]?\d{5,}\s*$")
_BANNER = re.compile(
    r"^\s*(#12;|i|confidential\b.*|highly confidential.*|.*subject to protective order.*|"
    r".*protective order.*|.*protected health information.*|nc-j\s?li\b.*|\{?photo\b.*)\s*$", re.I)
_MARKUP = re.compile(r"<!DOCTYPE|<html|<head>|<body", re.I)
_IMAGE = re.compile(r"<image\d+\.(png|jpe?g|gif)>|\[cid:[^\]]*\]|<mailto:[^>]*>", re.I)
_DISCLAIMER = re.compile(
    r"(this (e-?mail|message|communication|transmission)[^.]{0,120}(confidential|privileged|intended (only|solely))|"
    r"the information contained in this (e-?mail|message|communication|transmission)|"
    r"this information may be confidential|"
    r"confidentiality notice|this e-?mail has been scanned)", re.I)
# fragments of a printed disclaimer or signature image that the OCR has garbled, e.g.
# "f l cm are not th in :nded rc", "please advisc the sender immediately iy reply", and
# "27j, vfjpg", searched near the end of an OCR body
_GARBLED_FOOTER = re.compile(
    r"n?ot\s+th[ec]?\s+in\S{0,3}\s?:?\S{0,2}n?ded|:\S{0,2}ded\s+rc|ntended|intende|\btended\b|\btided\b|re\s+not\s+th|"
    r"sende\.|[s,]ender\s+i[mn]|senile|inunediat|immediat\S*\s+[bil]y\s+re|by\s+reply|"
    r"dential\s+or|f;dential|^\W*,?nfidential\W*$|ileg|\bilc|"
    r"transmitted\.?\s+with|without\s+retaining|retaining\s+a\s+c|delete\s+ti\b|delete\s+this\s+(e-?mail|message)|detete|lelffte|(?-i:\bpr\W*$)|jpg\b|\.jpa\b|zps", re.I)
_FRAGMENT = re.compile(r"^\W*\S{0,4}\W*$")  # a line of at most four visible characters
_NAME = re.compile(r"^[A-Z][a-z]{2,3}[.,!]?$")  # a short first name that signs an email
_WORD = re.compile(r"[A-Za-z]{3,}")
_EMAIL = re.compile(r"[\w.+'-]+@[\w-]+(\.[\w-]+)+")


# --- shared cleaning and rendering ----------------------------------------------

def render(to, sender, subject, body):
    """One email in the dataset layout, three header lines and then the body."""
    return f"To: {to}\nFrom: {sender}\nSubject: {subject}\n{body}"


def body_of(text):
    """The body of an email in the dataset layout, everything after the three headers."""
    return text.split("\n", 3)[3] if text.count("\n") >= 3 else ""


def clean_body(body, ocr=False):
    """Remove the non-message artefacts of a human body and normalise whitespace.

    Bates stamps, protective-order banners, and image placeholders are dropped line
    by line, everything from a legal disclaimer on is cut, and runs of blank lines
    are collapsed. For OCR text (``ocr``) a disclaimer that the OCR has garbled is
    cut as well. Greeting, sign-off, and signature stay, as they do in the dataset.
    """
    body = body.replace("\ufeff", "").replace("\r", "").replace("\xa0", " ").replace("\ufffd", " ")
    body = _IMAGE.sub("", body)
    lines = [l.rstrip() for l in body.split("\n") if not (_BATES.match(l) or _BANNER.match(l))]
    body = "\n".join(lines)
    for rx in (_DISCLAIMER, _MARKUP):
        m = rx.search(body)
        if m:
            body = body[: m.start()]
    if ocr:
        # a garbled footer is cut from its first fragment among the last eight filled
        # lines, together with the short OCR fragments in front of it and trailing
        # lines that hold no word of three letters
        lines = body.rstrip().split("\n")
        filled = [i for i, l in enumerate(lines) if l.strip()][-8:]
        hit = next((i for i in filled if _GARBLED_FOOTER.search(lines[i])), None)
        if hit is not None:
            lines = lines[:hit]
            while lines and (not lines[-1].strip() or (_FRAGMENT.match(lines[-1]) and not _NAME.match(lines[-1].strip()))):
                lines.pop()
        while lines and not _WORD.search(lines[-1]):
            lines.pop()
        body = "\n".join(lines)
    # trailing OCR debris, lines at the end that are mostly digits and punctuation
    lines = body.rstrip().split("\n")
    while lines and sum(ch.isalpha() for ch in lines[-1]) < 0.5 * max(1, len(lines[-1].replace(" ", ""))):
        lines.pop()
    body = re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
    return body.strip()


def single_message_reason(subject, body, n_recipients, sender, recipients=""):
    """Why an email fails the single-message rules, or None when it passes."""
    if not subject.strip() or _DATE_SUBJECT.match(subject) or ";" in subject:
        return "no subject"
    if _REPLY_SUBJECT.match(subject):
        return "reply, forward, or receipt subject"
    if _CALENDAR_SUBJECT.search(subject):
        return "calendar traffic"
    if not sender or _AUTOMATED_SENDER.search(sender):
        return "automated or missing sender"
    if not 1 <= n_recipients <= MAX_RECIPIENTS:
        return "recipient count"
    if _CHAIN.search(body):
        return "quoted or forwarded history"
    if any(_REDACTED.search(x) for x in (body, subject, sender, recipients)):
        return "redaction"
    if _BULLETIN.search(body):
        return "bulletin or list traffic"
    words = body.split()
    if not BUILD_WORDS[0] <= len(words) <= BUILD_WORDS[1]:
        return "length"
    if np.mean([w.strip(".,;:!?()\"'").isalpha() for w in words]) < 0.6:
        return "not prose"
    # tables and forms print one cell per line, prose does not
    filled = [l for l in body.split("\n") if l.strip()]
    if len(filled) >= 8 and np.mean([len(l.split()) <= 2 for l in filled]) > 0.6:
        return "not prose"
    return None


def _first(value):
    return (value[0] if isinstance(value, list) and value else value) or ""


def _people(values):
    """Email addresses from header values, or the display names where no address exists.

    The index stores each header as a list of strings that may hold several people.
    When any SMTP address is present the addresses are returned, otherwise the
    display names separated by semicolons, with Exchange directory paths removed.
    """
    joined = "; ".join(str(v) for v in (values if isinstance(values, list) else [values]) if v)
    addresses = [m.group(0).lower() for m in _EMAIL.finditer(joined)]
    if addresses:
        return list(dict.fromkeys(addresses))
    names = [re.sub(r"\s*/O=.*$|\s*<.*$", "", part).strip().strip("'\" ") for part in joined.split(";")]
    return [n for n in names if n]


# --- Enron ----------------------------------------------------------------------

def build_enron(path=ENRON_CSV, per_corpus=PER_CORPUS, seed=25):
    """Authored single messages from the Enron sent folders, rendered in the dataset layout.

    Downloads ``corbt/enron-emails`` once into the Hugging Face cache, keeps the sent
    folders of each custodian, applies the single-message rules, removes duplicate
    copies of one message across folders, samples ``per_corpus`` emails with a fixed
    seed, and writes them to ``path``. Returns the frame.
    """
    from datasets import load_dataset as hf_load
    ds = hf_load(ENRON_HF, split="train")
    ds = ds.filter(lambda b: [str(f).split("/")[1] in ENRON_SENT_FOLDERS if "/" in str(f) else False
                              for f in b["file_name"]], batched=True)
    rows, reasons = [], {}
    for r in ds:
        subject = (r["subject"] or "").strip()
        to = [t for t in (r["to"] or []) if t]
        body = clean_body(r["body"] or "")
        why = single_message_reason(subject, body, len(to), r["from"] or "", ", ".join(to))
        if why is None and not str(r["from"] or "").endswith("@enron.com"):
            why = "sender outside enron"
        if why:
            reasons[why] = reasons.get(why, 0) + 1
            continue
        rows.append({"id": r["message_id"], "source": "Enron", "group": "Enron",
                     "text": render(", ".join(to), r["from"], subject, body),
                     "body_words": len(body.split())})
    frame = pd.DataFrame(rows).drop_duplicates(subset="text")
    frame = frame.sample(n=min(per_corpus, len(frame)), random_state=seed).reset_index(drop=True)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    frame.to_csv(path, index=False)
    _write_ids("enron", frame, {"source": ENRON_HF, "folders": sorted(ENRON_SENT_FOLDERS),
                                "seed": seed, "rejected": reasons})
    return frame


# --- IDL ------------------------------------------------------------------------

def _idl_page(collection, start, rows, seed):
    params = {"q": IDL_QUERY, "fq": f"collectioncode:{collection}", "rows": rows, "start": start,
              "wt": "json", "omitHeader": "true", "sort": f"random_{seed} asc",
              "fl": "id,collectioncode,ti,ot,au,rc"}
    with urllib.request.urlopen(IDL_SOLR + "?" + urllib.parse.urlencode(params), timeout=120) as resp:
        return json.load(resp)["response"]["docs"]


def idl_body(doc):
    """The body of an IDL email, or None when the header block cannot be located.

    The OCR text carries the original header block in several layouts. The body
    starts after the line that holds the subject from the index metadata, once the
    remaining header lines, address continuations, and attachment names are skipped.
    A record whose subject cannot be found in its first lines has a broken layout
    and is rejected.
    """
    text = _first(doc.get("ot")).replace("\ufeff", "").replace("\r", "")
    subject = _first(doc.get("ti")).strip()
    if not text.strip() or not subject:
        return None
    lines = text.split("\n")
    anchor = next((i for i, l in enumerate(lines[:60])
                   if l.strip() == subject or l.strip().lower() == f"subject: {subject}".lower()
                   or l.strip().endswith(subject)), None)
    if anchor is None:
        return None
    # some layouts print further header labels after the subject, the body starts
    # after the last of them within the header zone
    j = anchor + 1
    labels = [i for i in range(anchor + 1, min(anchor + 16, len(lines))) if _HEADER_LINE.match(lines[i].strip())]
    if labels:
        j = labels[-1] + 1
    while j < len(lines):
        s = lines[j].strip()
        if (not s or _HEADER_LINE.match(s) or _ADDRESS_LINE.search(s) or _BATES.match(s) or _BANNER.match(s)
                or (_FILE_NAME.search(s) and len(s.split()) <= 12)):
            j += 1
            continue
        break
    return "\n".join(lines[j:])


def build_idl(path=IDL_CSV, per_corpus=PER_CORPUS, industries=None, seed=25,
              page_rows=500, max_pages=60):
    """Single emails of the IDL industries, rendered in the dataset layout.

    ``per_corpus`` is split evenly over the industries of ``IDL_INDUSTRIES`` and then
    over the collections of each industry. Every collection of the public Solr index
    is paged in a seeded random order until its share passes the single-message rules
    or ``max_pages`` pages are read. The index refuses offsets beyond
    ``IDL_MAX_START``, so a collection that needs more pages continues in a second
    random order and skips records already read. Writes the kept emails to ``path``
    and returns the frame.
    """
    industries = industries or IDL_INDUSTRIES
    pages_per_order = IDL_MAX_START // page_rows + 1
    rows, reasons, seen = [], {}, {}
    for industry, collections in industries.items():
        target = per_corpus // len(industries) // len(collections)
        for coll, company in collections.items():
            kept, read_ids = 0, set()
            for page in range(max_pages):
                order, offset = divmod(page, pages_per_order)
                docs = [d for d in _idl_page(coll, offset * page_rows, page_rows, seed + order) if d["id"] not in read_ids]
                read_ids.update(d["id"] for d in docs)
                seen[coll] = seen.get(coll, 0) + len(docs)
                for d in docs:
                    subject = _first(d.get("ti")).strip()
                    raw = idl_body(d)
                    if raw is None:
                        reasons["header layout"] = reasons.get("header layout", 0) + 1
                        continue
                    recipients = _people(d.get("rc"))
                    sender = (_people(d.get("au")) or [""])[0]
                    body = clean_body(raw, ocr=True)
                    why = single_message_reason(subject, body, len(recipients), sender, ", ".join(recipients))
                    if why:
                        reasons[why] = reasons.get(why, 0) + 1
                        continue
                    rows.append({"id": d["id"], "source": "IDL", "industry": industry, "group": company,
                                 "text": render(", ".join(recipients), sender, subject, body),
                                 "body_words": len(body.split())})
                    kept += 1
                    if kept >= target:
                        break
                if kept >= target or (offset == 0 and order > 0 and not docs):
                    break
    frame = pd.DataFrame(rows).drop_duplicates(subset="text").reset_index(drop=True)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    frame.to_csv(path, index=False)
    _write_ids("idl", frame, {"solr": IDL_SOLR, "query": IDL_QUERY,
                              "industries": {i: list(c) for i, c in industries.items()},
                              "seed": seed, "records_read": seen, "rejected": reasons})
    return frame


# --- loading --------------------------------------------------------------------

def _write_ids(name, frame, meta):
    os.makedirs(IDS_DIR, exist_ok=True)
    payload = {**meta, "kept": len(frame),
               "ids": {g: sub["id"].tolist() for g, sub in frame.groupby("group")}}
    with open(os.path.join(IDS_DIR, f"{name}_ids.json"), "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1)


def load_references(rebuild=False):
    """Ordered mapping of reference name to its frame, building a corpus when it is missing."""
    refs = {}
    for name, path, builder in [("Enron", ENRON_CSV, build_enron), ("IDL", IDL_CSV, build_idl)]:
        refs[name] = builder(path) if rebuild or not os.path.isfile(path) else pd.read_csv(path)
    return refs


def reference_info():
    """Build metadata of each reference (source, query, rejection counts) from the id files."""
    info = {}
    for name in ("enron", "idl"):
        p = os.path.join(IDS_DIR, f"{name}_ids.json")
        if os.path.isfile(p):
            with open(p, encoding="utf-8") as fh:
                meta = json.load(fh)
            meta.pop("ids", None)
            info[name] = meta
    return info
