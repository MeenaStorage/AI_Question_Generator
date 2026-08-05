UNIT_EXTRACTION_PROMPT = """
You are an AI assistant.

Extract syllabus units from the following text.

Return ONLY valid JSON:

{
  "units": [
    {
      "unit_no": 1,
      "title": "",
      "content": ""
    }
  ]
}

Syllabus:
{text}
"""