from django.shortcuts import render
from materials.models import StudyMaterial

from ai_engine.question_generator import QuestionGenerator


def generate_page(request, material_id):

    material = StudyMaterial.objects.get(id=material_id)

    if request.method == "POST":

        units = request.POST.getlist("units")

        difficulty = request.POST.get("difficulty")

        bloom = request.POST.get("bloom")

        count = int(request.POST.get("count"))

        result = QuestionGenerator.generate(
            material.extracted_text,
            units,
            difficulty,
            bloom,
            count,
        )

        return render(
            request,
            "question_generator/preview.html",
            {
                "questions": result["questions"],
                "material": material,
            },
        )

    return render(
        request,
        "question_generator/generate.html",
        {
            "material": material,
            "units": material.units_json,
        },
    )