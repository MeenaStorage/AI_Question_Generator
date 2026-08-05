from ai_engine.text_extractor import TextExtractor
from ai_engine.unit_extractor import UnitExtractor
from ai_engine.ai_provider import AIProvider


def process_syllabus(study_material):

    # Extract text
    text = TextExtractor.extract(
        study_material.uploaded_file.path
    )

    study_material.extracted_text = text
    study_material.status = "TEXT_EXTRACTED"
    study_material.save()

    # Extract units using AI
    units = UnitExtractor.extract(text)

    study_material.units_json = units
    study_material.status = "UNITS_EXTRACTED"
    study_material.save()

    return study_material


UNIT_PROMPT = """
Extract syllabus into structured units.

Return ONLY JSON:

{
  "units": [
    {
      "unit_no": 1,
      "title": "",
      "topics": []
    }
  ]
}

Text:
{text}
"""
