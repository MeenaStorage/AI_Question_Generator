from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from materials.models import StudyMaterial
from .forms import GenerateQuestionForm
from .services import QuestionGenerationService
from .models import QuestionPaper
from django.http import HttpResponse
from django.template.loader import render_to_string
from xhtml2pdf import pisa


# def question_generator_home(request):

#     materials = StudyMaterial.objects.filter(
#         status="UNITS_EXTRACTED"
#     )

#     return render(
#         request,
#         "materials/material_list.html",
#         {
#             "materials": materials
#         }
#     )

@login_required
def export_papers(request):
    materials = StudyMaterial.objects.all().order_by("-uploaded_at")

    return render(request, "question_generator/export_papers.html", {
        "materials": materials
    })

def generate_questions(request, material_id):

    material = get_object_or_404(
        StudyMaterial,
        id=material_id,
    )


    if request.method == "POST":

        form = GenerateQuestionForm(request.POST)


        if form.is_valid() or request.POST.getlist("marks[]"):

            # ==========================
            # Selected Units
            # ==========================

            units = request.POST.getlist(
                "units"
            )

           
            # ==========================
            # Question Pattern
            # ==========================

            difficulty = form.cleaned_data.get(
                "difficulty",
                "Medium"
            )

            bloom = form.cleaned_data.get(
                "bloom",
                "Understand"
            )

            question_type = form.cleaned_data.get(
                "question_type",
                "Mixed"
            )


            sections = request.POST.getlist("sections[]")
            pattern_units = request.POST.getlist("pattern_units[]")
            marks = request.POST.getlist("marks[]")
            counts = request.POST.getlist("counts[]")


            question_pattern = []

            for section, unit, mark, count in zip(
                sections,
                pattern_units,
                marks,
                counts,
            ):
                question_pattern.append(
                    {
                        "section": section,
                        "unit": int(unit),
                        "marks": int(mark),
                        "count": int(count),
                    }
                )

                print("=" * 40)
                print("QUESTION PATTERN")
                print("=" * 40)

                for item in question_pattern:
                    print(item)

                print("=" * 40)


            # ==========================
            # Generate Paper
            # ==========================

            paper = QuestionGenerationService.generate_and_save_paper(
                teacher=request.user,
                material=material,
                units=units,
                difficulty=form.cleaned_data["difficulty"],
                bloom=form.cleaned_data["bloom"],
                question_type=form.cleaned_data["question_type"],
                question_pattern=question_pattern,
            )


            return redirect(
                "question_preview",
                paper.id
            )


        else:

            print("==============================")
            print("FORM ERROR")
            print(form.errors)
            print("==============================")


    else:

        form = GenerateQuestionForm()


    return render(
        request,
        "question_generator/question_preview.html",
        {
            "material": material,
            "form": form,
        },
    )

def question_paper_list(request, material_id):

    material = get_object_or_404(StudyMaterial, id=material_id)
    papers = QuestionPaper.objects.filter(study_material=material).order_by("-created_at")

    return render(
        request,
        "materials/question_paper_list.html",
        {
            "material": material,
            "papers": papers,
        },
    )


# def question_paper_detail(request, paper_id):

#     paper = get_object_or_404(QuestionPaper, id=paper_id)

#     return render(
#         request,
#         "materials/question_paper_detail.html",
#         {
#             "paper": paper,
#         },
#     )


def question_paper_detail(request, paper_id):

    paper = get_object_or_404(
        QuestionPaper,
        id=paper_id
    )

    section_a = paper.questions.filter(
        section="A"
    ).order_by("sequence")

    section_b = paper.questions.filter(
        section="B"
    ).order_by("sequence")

    section_c = paper.questions.filter(
        section="C"
    ).order_by("sequence")

    print("A:", section_a.count())
    print("B:", section_b.count())
    print("C:", section_c.count())

    return render(
        request,
        "materials/question_paper_detail.html",
        {
            "paper": paper,
            "section_a": section_a,
            "section_b": section_b,
            "section_c": section_c,
        }
    )

def question_preview(request, paper_id): 
    paper = get_object_or_404( QuestionPaper, id=paper_id ) 
    questions = paper.questions.all().order_by( "sequence" ) 
    return render( 
        request, 
        "question_generator/question_preview.html", 
        { 
            "paper": paper, "questions": questions, 
        } 
        )

def download_answer_key_word(request, paper_id):

    paper = get_object_or_404(
        QuestionPaper,
        id=paper_id
    )


    section_a = paper.questions.filter(
        section="A"
    ).order_by("sequence")


    section_b = paper.questions.filter(
        section="B"
    ).order_by("sequence")


    section_c = paper.questions.filter(
        section="C"
    ).order_by("sequence")



    html = render_to_string(
        "question_generator/answer_key_word.html",
        {
            "paper": paper,
            "section_a": section_a,
            "section_b": section_b,
            "section_c": section_c,
        }
    )


    response = HttpResponse(
        html,
        content_type="application/msword"
    )


    response["Content-Disposition"] = (
        f'attachment; filename="Answer_Key_{paper.id}.doc"'
    )


    return response

def download_question_word(request, paper_id):

    paper = get_object_or_404(
        QuestionPaper,
        id=paper_id
    )


    section_a = paper.questions.filter(
        section="A"
    ).order_by("sequence")


    section_b = paper.questions.filter(
        section="B"
    ).order_by("sequence")


    section_c = paper.questions.filter(
        section="C"
    ).order_by("sequence")



    html = render_to_string(
        "materials/question_paper_detail.html",
        {
            "paper": paper,
            "section_a": section_a,
            "section_b": section_b,
            "section_c": section_c,
        },
        request=request
    )



    response = HttpResponse(
        html,
        content_type="application/msword"
    )


    response["Content-Disposition"] = (
        f'attachment; filename="Question_Paper_{paper.id}.doc"'
    )


    return response

def download_question_pdf(request, paper_id):

    paper = get_object_or_404(
        QuestionPaper,
        id=paper_id
    )


    section_a = paper.questions.filter(
        section="A"
    ).order_by("sequence")


    section_b = paper.questions.filter(
        section="B"
    ).order_by("sequence")


    section_c = paper.questions.filter(
        section="C"
    ).order_by("sequence")



    html = render_to_string(
        "materials/question_paper_detail.html",
        {
            "paper": paper,
            "section_a": section_a,
            "section_b": section_b,
            "section_c": section_c,
        },
        request=request
    )



    response = HttpResponse(
        content_type="application/pdf"
    )


    response["Content-Disposition"] = (
        f'attachment; filename="Question_Paper_{paper.id}.pdf"'
    )



    pisa_status = pisa.CreatePDF(
        html,
        dest=response
    )


    if pisa_status.err:
        return HttpResponse(
            "PDF generation failed"
        )


    return response