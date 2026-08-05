import json

from openai import OpenAI

from django.conf import settings


class AIProvider:
    """
    Handles communication with OpenAI.
    """

    def __init__(self):
        self.client = OpenAI(
            api_key=settings.OPENAI_API_KEY
        )

        self.model = settings.OPENAI_MODEL

    def ask(self, prompt):

        response = self.client.responses.create(
            model=self.model,
            input=prompt,
        )

        return response.output_text.strip()

    def ask_json(self, prompt):

        result = self.ask(prompt)

        return json.loads(result)