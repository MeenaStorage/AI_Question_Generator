from django.db import models
from django.contrib.auth.models import User


class StudyMaterial(models.Model):
    """
    Stores study materials uploaded by teachers.
    """

    FILE_TYPES = [
        ("PDF", "PDF"),
        ("DOCX", "DOCX"),
        ("PPTX", "PPTX"),
        ("TXT", "TXT"),
    ]

    STATUS_CHOICES = [
        ("UPLOADED", "Uploaded"),
        ("PROCESSING", "Processing"),
        ("PROCESSED", "Processed"),
        ("FAILED", "Failed"),
    ]

    teacher = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="study_materials",
    )

    title = models.CharField(max_length=200)

    subject = models.CharField(max_length=100)

    department = models.CharField(max_length=100)

    semester = models.CharField(max_length=20)

    uploaded_file = models.FileField(
        upload_to="study_materials/"
    )

    file_type = models.CharField(
        max_length=10,
        choices=FILE_TYPES,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="UPLOADED",
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title