from django import forms
from .models import StudyMaterial


class StudyMaterialForm(forms.ModelForm):

    class Meta:
        model = StudyMaterial

        fields = [
            "course_code",
            "title",
            "subject",
            "department",
            "semester",
            "academic_year",
            "uploaded_file",
        ]
        widgets = {
            "course_code": forms.TextInput(attrs={"class": "form-control"}),
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "subject": forms.TextInput(attrs={"class": "form-control"}),
            "department": forms.TextInput(attrs={"class": "form-control"}),
            "semester": forms.TextInput(attrs={"class": "form-control"}),
            "academic_year": forms.TextInput(attrs={"class": "form-control"}),
            "file_type": forms.Select(attrs={"class": "form-select"}),
            "uploaded_file": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }