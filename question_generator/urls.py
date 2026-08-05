from django.urls import path
from . import views

urlpatterns = [

    path(
        "<int:material_id>/",
        views.generate_page,
        name="generate_questions",
    ),

]