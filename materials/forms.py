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
            "file_type",
        ]