from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import StudyMaterial
from .forms import StudyMaterialForm

@login_required
def material_list(request):
    materials = StudyMaterial.objects.all().order_by("-uploaded_at")
    return render(request, "materials/material_list.html", {"materials": materials})

@login_required
def material_upload(request):
    if request.method == "POST":
        form = StudyMaterialForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.teacher = request.user
            obj.document_type = "SYLLABUS"
            obj.save()
            return redirect("material_list")
    else:
        form = StudyMaterialForm()

    return render(request, "materials/material_upload.html", {"form": form})