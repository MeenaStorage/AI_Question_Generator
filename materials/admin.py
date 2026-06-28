from django.contrib import admin
from .models import StudyMaterial


@admin.register(StudyMaterial)
class StudyMaterialAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "teacher",
        "subject",
        "department",
        "semester",
        "file_type",
        "status",
        "uploaded_at",
    )

    search_fields = (
        "title",
        "subject",
        "department",
    )

    list_filter = (
        "file_type",
        "status",
        "department",
    )