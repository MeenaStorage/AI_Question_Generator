from .ai_provider import AIProvider
from .prompts.question_generation_prompt import QUESTION_GENERATION_PROMPT


class QuestionGenerator:

    @staticmethod
    def generate(
        text,
        units,
        difficulty,
        bloom,
        count,
    ):

        prompt = QUESTION_GENERATION_PROMPT.format(
            text=text,
            units=", ".join(units),
            difficulty=difficulty,
            bloom=bloom,
            count=count,
        )

        ai = AIProvider()

        return ai.ask_json(prompt)