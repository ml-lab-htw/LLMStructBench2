from dotenv import load_dotenv
from openai import OpenAI
import os
import json

class OpenAIAdapter:
    HOST = "https://api.openai.com/v1"
    MODEL = "gpt-5.4"
    #MODEL = "gpt-4o-mini"
    TIMEOUT = 120

    DEFAULT_OPTIONS = {
        "temperature": 1,
        "top_p": 0.9,
        "seed": 88321, #87654
    }

    @staticmethod
    def _get_client():
        load_dotenv()
        return OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    @classmethod
    def get_models(cls):
        client = cls._get_client()
        try:
            result = client.models.list()
            return [m.id for m in result.data]
        except Exception as e:
            print(f"Failed to fetch models: {e}")
            return False


    @classmethod
    def completion(cls, prompt, schema):
        client = cls._get_client()

        opts = dict(cls.DEFAULT_OPTIONS)

        kwargs = {
            "model": cls.MODEL,
            "messages":[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            "response_format": {
                "type": "json_schema",
                "json_schema": {
                    "name": "structured_output",
                    "schema": schema,
                    "strict": True,
                },
            },
            "temperature": opts.get("temperature"),
            "top_p": opts.get("top_p"),
            "seed": opts.get("seed")
        }

        print(f"Prompting using model {cls.MODEL}...")
        response = client.chat.completions.create(**kwargs)

        input_tokens = output_tokens = 0
        if getattr(response, "usage", None):
            total_tokens = getattr(response.usage, "total_tokens", 0)
            input_tokens = getattr(response.usage, "prompt_tokens", 0)
            output_tokens = getattr(response.usage, "completion_tokens", 0)
            print(
                f"Token usage - total: {total_tokens}, "
                f"prompt: {input_tokens}, completion: {output_tokens}"
            )

        print("Received content choices", len(response.choices))
        content = response.choices[0].message.content
        return json.loads(content), (input_tokens, output_tokens)


