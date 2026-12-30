"""Adapter for the LiteLLM service of the KI-Werkstatt (OpenAI-compatible chat API).

The default service runs behind https://f2ki-h100-1.f2.htw-berlin.de:11435/v1 and is
only reachable inside the HTW network or through the HTW VPN. Always use the full host
name, other names fail the certificate check, and never disable that check. Any other
OpenAI-compatible endpoint can be used by setting ``LITE_LLM_BASE_URL`` and
``LITE_LLM_MODEL``.

The API key is read from the environment variable ``LITE_LLM_API``. A ``.env`` file in
the repository root (or the current directory) is loaded when python-dotenv is
installed, so the key never has to appear in code or on the command line.

``completion`` returns the same dict as the former Ollama adapter, so the validator
code does not change:

    {"result": <dict for a schema call, str otherwise, None on failure>,
     "time": <seconds of wall time>, "token": <completion tokens>, "info": {...}}

The call is thread-safe. Every thread gets its own HTTP session, so main.py can run
several requests in parallel (the service allows up to five).
"""

import json
import os
import re
import threading
import time
from pathlib import Path

import ftfy
import requests

from utils.colors import CliColors as cli

try:
    from dotenv import load_dotenv
except ModuleNotFoundError:  # pragma: no cover
    load_dotenv = None


def _load_env():
    """Load a .env file from the repository root or the current directory, if present."""
    if load_dotenv is None:
        return
    repo_root = Path(__file__).resolve().parents[2]
    for candidate in (repo_root / ".env", Path.cwd() / ".env"):
        if candidate.exists():
            load_dotenv(candidate, override=False)


_load_env()


class LiteLlmApi:

    BASE_URL = os.environ.get("LITE_LLM_BASE_URL", "https://f2ki-h100-1.f2.htw-berlin.de:11435/v1").rstrip("/")
    API_KEY_ENV = "LITE_LLM_API"
    DEFAULT_MODEL = os.environ.get("LITE_LLM_MODEL", "qwen3.8-27b")

    TIMEOUT = 720           # seconds per request
    MAX_RETRIES = 4         # retries after the first attempt on transient failures
    RETRY_BACKOFF = 5.0     # seconds, doubled after every retry
    RETRY_STATUS = {408, 409, 425, 429, 500, 502, 503, 504}

    FALSE_RETURN = {"result": None, "time": 0, "token": 0, "info": {}}

    # Sampling options. They mirror the options of the former Ollama runs (low
    # temperature, fixed seed) so that the verdicts stay as deterministic as the
    # server allows. top_k and repetition_penalty are vLLM extensions of the
    # OpenAI request body.
    DEFAULT_OPTIONS = {
        "temperature": 0.1,
        "top_p": 0.9,
        "top_k": 40,
        "repetition_penalty": 1.1,
        "seed": 87654,
        # cap on generated tokens including the thinking block; a reply that hits
        # the cap is treated as a failed call instead of a truncated JSON answer
        "max_tokens": 12000,
    }

    _local = threading.local()

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @classmethod
    def _api_key(cls):
        key = os.environ.get(cls.API_KEY_ENV, "").strip()
        if not key:
            raise RuntimeError(
                f"No API key found. Set {cls.API_KEY_ENV} in the environment or in the .env "
                f"file of the repository root."
            )
        return key

    @classmethod
    def _session(cls):
        session = getattr(cls._local, "session", None)
        if session is None:
            session = requests.Session()
            session.headers.update({
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Authorization": f"Bearer {cls._api_key()}",
            })
            cls._local.session = session
        return session

    @staticmethod
    def fix_invalid_escapes(s):
        if not isinstance(s, str):
            return s
        try:
            return ftfy.fix_text(s)
        except Exception as e:  # pragma: no cover
            cli.warning(f"Encoding failed for text: {e}")
            return s

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    @classmethod
    def get_models(cls):
        """Ids of the models the service offers, or False when the call fails."""
        try:
            response = cls._session().get(f"{cls.BASE_URL}/models", timeout=60)
        except requests.RequestException as e:
            cli.error(f"Model list request failed: {e}")
            return False
        if response.status_code != 200:
            cli.error(f"Model list request failed with status {response.status_code}: {response.text[:300]}")
            return False
        return [m.get("id") for m in response.json().get("data", [])]

    @classmethod
    def completion(cls, prompt: str, model=None, schema=None, options=None, think=True):
        """Send one user prompt as a chat request and return the adapter dict.

        ``schema`` is a JSON schema that the server enforces on the answer
        (structured output). ``think`` switches the thinking mode of the model on
        or off through the chat template.
        """
        return cls.chat([{"role": "user", "content": prompt}], model=model, schema=schema,
                        options=options, think=think)

    @classmethod
    def chat(cls, messages, model=None, schema=None, options=None, think=True):
        payload = {
            "model": model or cls.DEFAULT_MODEL,
            "messages": messages,
            "stream": False,
            **cls.DEFAULT_OPTIONS,
            **(options or {}),
            "chat_template_kwargs": {"enable_thinking": bool(think)},
        }
        if schema is not None:
            payload["response_format"] = {
                "type": "json_schema",
                "json_schema": {"name": "answer", "schema": schema},
            }
        return cls._request(payload, force_json=schema is not None)

    # ------------------------------------------------------------------
    # Transport
    # ------------------------------------------------------------------

    @classmethod
    def _request(cls, payload, force_json: bool):
        url = f"{cls.BASE_URL}/chat/completions"
        delay = cls.RETRY_BACKOFF
        last_error = ""
        for attempt in range(cls.MAX_RETRIES + 1):
            start = time.perf_counter()
            try:
                response = cls._session().post(url, json=payload, timeout=cls.TIMEOUT)
            except requests.exceptions.SSLError as e:
                # a certificate problem does not go away by retrying
                cli.error(f"TLS error, check that the full host name is used: {e}")
                return cls.FALSE_RETURN
            except requests.RequestException as e:
                last_error = f"{type(e).__name__}: {e}"
            else:
                elapsed = time.perf_counter() - start
                if response.status_code == 200:
                    return cls._parse(response, elapsed, force_json)
                last_error = f"status {response.status_code}: {response.text[:300]}"
                if response.status_code not in cls.RETRY_STATUS:
                    cli.error(f"Request failed with {last_error}")
                    return cls.FALSE_RETURN
            if attempt < cls.MAX_RETRIES:
                cli.warning(f"Request failed ({last_error}), retry {attempt + 1}/{cls.MAX_RETRIES} in {delay:.0f}s")
                time.sleep(delay)
                delay *= 2
        cli.error(f"Request failed after {cls.MAX_RETRIES + 1} attempts ({last_error})")
        return cls.FALSE_RETURN

    @classmethod
    def _parse(cls, response, elapsed, force_json):
        try:
            data = response.json()
            choice = data["choices"][0]
            message = choice.get("message") or {}
            content = message.get("content") or ""
            tokens = int((data.get("usage") or {}).get("completion_tokens") or 0)
        except (ValueError, KeyError, IndexError, TypeError) as e:
            cli.error(f"Unexpected response format: {e}")
            return cls.FALSE_RETURN

        if choice.get("finish_reason") == "length":
            cli.warning("The answer hit the token cap before it was complete")
            return cls.FALSE_RETURN

        info = {"thinking": bool(message.get("reasoning_content")), "markdown": False}
        result = {"result": str(content), "time": round(elapsed, 3), "token": tokens, "info": info}
        if not force_json:
            return result

        text = content.strip()
        # a thinking block in the content means the server did not split it off
        text = re.sub(r"^\s*<think>.*?</think>\s*", "", text, flags=re.DOTALL).strip()
        match = re.search(r"```json(.*?)```", text, re.DOTALL)
        if match:
            text = match.group(1).strip()
            info["markdown"] = True
        # Parse the raw answer first. The server enforces the schema, so it is valid
        # JSON, and ftfy would turn typographic quotes that the model copies from an
        # email into plain double quotes, which breaks the JSON. ftfy is only a
        # fallback for an answer with broken escapes.
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            try:
                parsed = json.loads(cls.fix_invalid_escapes(text))
            except json.JSONDecodeError as e:
                cli.error(f"Failed to decode JSON: {e}")
                return cls.FALSE_RETURN
        if not isinstance(parsed, dict):
            cli.error("The answer is valid JSON but not an object")
            return cls.FALSE_RETURN
        result["result"] = parsed
        return result
