QUESTION_GENERATION_PROMPT = """
You are an experienced university professor.

Based on the syllabus below, generate examination questions.

Syllabus:
{text}

Generate questions only from these units:
{units}

Difficulty:
{difficulty}

Bloom's Taxonomy:
{bloom}

Number of Questions:
{count}

Return ONLY valid JSON.

{
    "questions": [
        {
            "question_no": 1,
            "question": "...",
            "unit": 1,
            "difficulty": "...",
            "bloom_level": "...",
            "marks": 10
        }
    ]
}
"""