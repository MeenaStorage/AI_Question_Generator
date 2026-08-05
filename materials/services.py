from ai_engine.text_extractor import TextExtractor


def process_uploaded_material(study_material):
    """
    ONLY upload processing
    NO AI here
    """

    file_path = study_material.uploaded_file.path

    text = TextExtractor.extract(file_path)

    study_material.extracted_text = text
    study_material.status = "TEXT_EXTRACTED"

    study_material.save()

    return study_material