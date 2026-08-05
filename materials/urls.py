from django.urls import path
from . import views

urlpatterns = [
    path("", views.material_list, name="material_list"),
    path("upload/", views.material_upload, name="material_upload"),
    path("analyze/<int:material_id>/", views.analyze_syllabus, name="analyze_syllabus"),
    path("units/<int:material_id>/", views.view_units, name="view_units"),
    path("generate/<int:material_id>/", views.generate_questions, name="generate_questions"),
    path("select/<int:material_id>/", views.unit_selection, name="unit_selection"),
    path("generate-api/<int:material_id>/", views.generate_questions_api, name="generate_questions_api"),
    path("papers/<int:material_id>/", views.question_paper_list, name="question_paper_list"),
    path("paper/<int:paper_id>/", views.question_paper_detail, name="question_paper_detail"),
    path("export/pdf/<int:paper_id>/", views.export_question_paper_pdf, name="export_question_paper_pdf"),
]