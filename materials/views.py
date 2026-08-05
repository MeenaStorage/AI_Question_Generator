from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import StudyMaterial
from .forms import StudyMaterialForm
from .services import process_uploaded_material
from django.http import JsonResponse
from .models import GeneratedQuestionPaper
from ai_engine.unit_extractor import UnitExtractor
from ai_engine.question_generator import QuestionGenerator
from django.views.decorators.csrf import csrf_exempt
import json
from django.http import HttpResponse
from reportlab.pdfgen import canvas



@login_required
def material_list(request):
    materials = StudyMaterial.objects.all().order_by("-uploaded_at")

    return render(request, "materials/material_list.html", {
        "materials": materials
    })


@login_required
def material_upload(request):
    if request.method == "POST":
        form = StudyMaterialForm(request.POST, request.FILES)

        if form.is_valid():
            obj = form.save(commit=False)
            obj.teacher = request.user
            obj.document_type = "SYLLABUS"
            obj.status = "UPLOADED"
            obj.save()

            # ONLY TEXT EXTRACTION NOW (no AI)
            process_uploaded_material(obj)

            return redirect("material_list")

    else:
        form = StudyMaterialForm()

    return render(request, "materials/material_upload.html", {"form": form})

@login_required
def analyze_syllabus(request, material_id):

    material = StudyMaterial.objects.get(id=material_id)

    if not material.extracted_text:
        return JsonResponse({"error": "No text found"})

    result = UnitExtractor.extract(material.extracted_text)

    material.units_json = result
    material.status = "UNITS_EXTRACTED"
    material.save()

    return JsonResponse(result)

@login_required
def view_units(request, material_id):

    material = StudyMaterial.objects.get(id=material_id)

    return render(request, "materials/view_units.html", {
        "material": material,
        "units": material.units_json
    })

@login_required
def generate_questions(request, material_id):

    material = StudyMaterial.objects.get(id=material_id)

    if not material.units_json:
        return JsonResponse({
            "error": "Units not found. Please analyze syllabus first."
        })

    try:
        # Example inputs (you will later take from UI form)
        units = [u["title"] for u in material.units_json["units"]]

        difficulty = request.GET.get("difficulty", "medium")
        bloom = request.GET.get("bloom", "understand")
        count = request.GET.get("count", 10)

        # CALL AI
        result = QuestionGenerator.generate(
            text=material.extracted_text,
            units=units,
            difficulty=difficulty,
            bloom=bloom,
            count=count
        )

        return JsonResponse({
            "message": "Questions generated successfully",
            "questions": result
        })

    except Exception as e:

        material.status = "FAILED"
        material.save()

        return JsonResponse({
            "error": str(e)
        })
    
@login_required
def unit_selection(request, material_id):

    material = StudyMaterial.objects.get(id=material_id)

    return render(request, "materials/unit_selection.html", {
        "material": material,
        "units": material.units_json.get("units", []) if material.units_json else []
    })

@login_required
def generate_questions_api(request, material_id):

    material = StudyMaterial.objects.get(id=material_id)

    if request.method == "POST":

        data = request.POST

        selected_units = data.getlist("units")
        difficulty = data.get("difficulty", "medium")
        bloom = data.get("bloom", "understand")
        count = int(data.get("count", 10))

        # STEP 1: CALL AI
        result = QuestionGenerator.generate(
            text=material.extracted_text,
            units=selected_units,
            difficulty=difficulty,
            bloom=bloom,
            count=count
        )

        # STEP 2: SAVE TO DATABASE  ⭐ THIS IS STEP D
        paper = GeneratedQuestionPaper.objects.create(
            material=material,
            selected_units=selected_units,
            difficulty=difficulty,
            bloom=bloom,
            question_count=count,
            questions_json=result
        )

        # STEP 3: UPDATE STATUS (optional but good)
        material.status = "QUESTIONS_GENERATED"
        material.save()

        # STEP 4: RETURN RESPONSE
        return JsonResponse({
            "paper_id": paper.id,
            "message": "Questions generated and saved successfully",
            "questions": result
        })
    
@login_required
def question_paper_list(request, material_id):
    material = StudyMaterial.objects.get(id=material_id)
    papers = GeneratedQuestionPaper.objects.filter(material=material).order_by("-created_at")
    return render(request, "materials/question_paper_list.html", {
        "material": material,
        "papers": papers
})

@login_required
def question_paper_detail(request, paper_id):
     paper = GeneratedQuestionPaper.objects.get(id=paper_id)
     return render(request, "materials/question_paper_detail.html", {
         "paper": paper
})

@login_required
def export_question_paper_pdf(request, paper_id):

    paper = GeneratedQuestionPaper.objects.get(id=paper_id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="question_paper_{paper.id}.pdf"'

    p = canvas.Canvas(response)

    y = 800

    # HEADER
    p.setFont("Helvetica-Bold", 14)
    p.drawString(200, y, "QUESTION PAPER")
    y -= 40

    p.setFont("Helvetica", 11)
    p.drawString(50, y, f"Difficulty: {paper.difficulty}")
    y -= 20
    p.drawString(50, y, f"Bloom Level: {paper.bloom}")
    y -= 20
    p.drawString(50, y, f"Total Questions: {paper.question_count}")
    y -= 40

    # QUESTIONS
    p.setFont("Helvetica", 10)

    questions = paper.questions_json

    # safe handling if JSON string
    if isinstance(questions, dict):
        questions = questions.get("questions", [])

    for i, q in enumerate(questions, 1):

        text = f"{i}. {q}"

        p.drawString(50, y, text)
        y -= 20

        if y < 100:
            p.showPage()
            y = 800

    p.save()

    return response
