from django.shortcuts import render

def material_list(request):
    return render(request, "materials/material_list.html")