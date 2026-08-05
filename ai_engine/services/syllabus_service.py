from ai_engine.text_extractor import TextExtractor
from ai_engine.unit_extractor import UnitExtractor


def process_syllabus(study_material):
    """
    STEP A + STEP B COMBINED
    (Upload + Unit extraction)
    """

    # 1. Extract text
    text = TextExtractor.extract(
        study_material.uploaded_file.path
    )

    study_material.extracted_text = text
    study_material.status = "TEXT_EXTRACTED"
    study_material.save()

    # 2. Extract units using AI
    units = UnitExtractor.extract(text)

    study_material.units_json = units
    study_material.status = "UNITS_EXTRACTED"
    study_material.save()

    return study_material