import os
from pathlib import Path

import requests
import json
import re
import ftfy
from dotenv import load_dotenv
from utils.colors import CliColors as cli

# The server address and its bearer token are never stored in this file. They are
# read from OLLAMA_API_HOST, OLLAMA_API_PORT and OLLAMA_API_KEY in the .env file of
# the project root (see .env.example).
load_dotenv(Path(__file__).resolve().parents[2] / ".env")


class OllamaApi:

    # Host and port of the Ollama server, read from OLLAMA_API_HOST and OLLAMA_API_PORT
    # in the .env file of the project root. Without them a local server is used.
    HOST = (os.getenv("OLLAMA_API_HOST") or "http://localhost").rstrip("/")
    PORT = os.getenv("OLLAMA_API_PORT") or "11434"

    TIMEOUT = 720
    STREAM_RESPONSE = False # Only for debug purposes. !! Testing will not work !!

    FALSE_RETURN = {"result": None, "time": 0, "token": 0, "info": {}}

    DEFAULT_OPTIONS = {
        "num_ctx": 16384,     # Default: 2048 — raised so the long evidence/judgement
                              # prompts + full email + thinking block don't overflow
                              # the window and get silently truncated.
        "repeat_last_n": 64,    # Default: 64, 0 = disabled, -1 = num_ctx
        "repeat_penalty": 1.1,  # Default: 1.1
        "temperature": 0.1,     # Default: 0.8 -> lower = more deterministic
        "seed": 87654,          # Default: 0 -> FIXED SEED
        "stop": [],             # No default: []
        "num_predict": -1,    # Default: -1 = infinite generation
        "top_k": 40,            # Default: 40
        "top_p": 0.9,           # Default: 0.9
        "min_p": 0.0            # Default: 0.0
    }

    @staticmethod
    def fix_invalid_escapes(s):

        if not isinstance(s, str):
            return s

        try:
            s_re = ftfy.fix_text(s)
            if s_re != s:
                s = s_re
        except Exception as e:
            cli.warning(f"Encoding failed for text: {e}")

        return s

    @staticmethod
    def _headers(json_body=False):
        """Request headers. The Authorization header is only sent when a token is set."""
        headers = {"accept": "application/json"}
        if json_body:
            headers["Content-Type"] = "application/json"
        token = os.getenv("OLLAMA_API_KEY")
        if token:
            headers["Authorization"] = f"Bearer {token}"
        return headers

    @classmethod
    def get_models(cls):
        url = f"{cls.HOST}:{cls.PORT}/api/tags"
        headers = cls._headers()
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            cli.error(f"Request failed with status {response.status_code}: {response.text}")
            return False
        else:
            try:
                json_data = response.json()
                return json_data.get("models")

            except json.JSONDecodeError as e:
                cli.error(f"Failed to parse JSON: {e}")
                return False

    @classmethod
    def completion(cls, prompt:str, model="phi4:latest", schema=None, options=None, think=True):
        payload = {
            "model": model,
            "prompt" : prompt,
            "stream": cls.STREAM_RESPONSE,
            "options": {
                **cls.DEFAULT_OPTIONS,
                **options
            } if options is not None else cls.DEFAULT_OPTIONS,
            "think": think
        }
        if schema is not None:
            payload["format"] = schema

        return cls.api_request(payload, force_json=False if schema is None else True)

    @classmethod
    def chat(cls, chat, model="phi4:latest", schema=None, options=None, think=True):
        payload = {
            "model": model,
            "messages": chat,
            "stream": cls.STREAM_RESPONSE,
            "options": {
                **cls.DEFAULT_OPTIONS,
                **options
            } if options is not None else cls.DEFAULT_OPTIONS,
            "think": think
        }
        if schema is not None:
            payload["format"] = schema

        return cls.api_request(payload, force_json=True)

    @classmethod
    def api_request(cls, payload, force_json:bool):
        if "messages" in payload:
            # Chat Request
            url = f"{cls.HOST}:{cls.PORT}/api/chat"
        else:
            # Completion Request
            url = f"{cls.HOST}:{cls.PORT}/api/generate"

        headers = cls._headers(json_body=True)

        try:
            response = requests.post(url, headers=headers, json=payload, stream=cls.STREAM_RESPONSE, timeout=cls.TIMEOUT)

            if cls.STREAM_RESPONSE:
                for line in response.iter_lines(decode_unicode=True):
                    try:
                        chunk = json.loads(line)

                        if 'message' in chunk and 'content' in chunk['message']:
                            content = chunk['message']['content']
                            print(content, end='', flush=True)

                        if 'done' in chunk and chunk['done']:
                            break  # Exit the loop if done is True
                    except json.JSONDecodeError as e:
                        cli.error(f"Failed to decode JSON during streaming: {e}")
                return cls.FALSE_RETURN
            else:
                return cls.secure_json_response(response) if force_json else cls.secure_text_response(response)

        except requests.exceptions.Timeout:
            cli.error(f"The request took to long. Adjust the timeout ({cls.TIMEOUT}) as needed")
            return cls.FALSE_RETURN
        except Exception as e:
            print(f"Request exception: {e}")
            return cls.FALSE_RETURN



    @classmethod
    def secure_json_response(cls, response):

        text_response = cls.secure_text_response(response)

        message = str(text_response.get("result"))
        if message is None or not isinstance(message, str) or message.strip() == "":
            return text_response

        markdown_response = False
        thinking_block = False

        if message.strip().startswith("<think>"):
            cli.warning('Model returned <think> reasoning block before JSON')
            message = re.sub(r"^\s*<think>.*?</think>\s*", "", message, flags=re.DOTALL).strip()
            thinking_block = True

        match = re.search(r'```json(.*?)```', message, re.DOTALL)
        if match:
            # Remove everything except the content in "```json" to "```"
            cli.warning('Model returned markdown instead of only JSON')
            message = match.group(1).strip()
            markdown_response = True

        try:
            # Try to parse To json
            result = json.loads(cls.fix_invalid_escapes(message))

            # Overwrite text result with json dict
            text_response["result"] = dict(result)
            text_response["info"] = {
                "thinking": thinking_block,
                "markdown": markdown_response
            }
            return text_response

        except json.JSONDecodeError as e:
            cli.error(f"Failed to decode JSON: {e}")
            return cls.FALSE_RETURN

        except Exception as e:
            cli.error(f"Failed to parse JSON: {e}")
            return cls.FALSE_RETURN

    @classmethod
    def secure_text_response(cls, response):
        if response.status_code != 200:
            cli.error(f"Request failed at request level with status {response.status_code}: {response.text}")
            return cls.FALSE_RETURN

        try:
            parsed_json = response.json()

            if 'done' not in parsed_json or parsed_json.get('done') is False:
                cli.warning("Response has returned but Model didn't complete the answer")
                return cls.FALSE_RETURN

            # LLM Chat return as string
            message = parsed_json.get('message').get('content') if "message" in parsed_json else parsed_json.get('response')

            microseconds_elapsed = parsed_json.get('total_duration')
            seconds_elapsed = round(microseconds_elapsed / 1000000000, 3)
            token_count = parsed_json.get('eval_count')

            return {
                "result": str(message),
                "time": float(seconds_elapsed),
                "token": int(token_count),
                "info": {}
            }

        except json.JSONDecodeError as e:
            cli.error(f"Failed to decode JSON: {e}")
            return cls.FALSE_RETURN

        except Exception as e:
            cli.error(f"Failed to parse JSON: {e}")
            return cls.FALSE_RETURN