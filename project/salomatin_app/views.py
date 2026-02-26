from django.shortcuts import render

def render_index(request):
    return render(request, 'salomatin_app/index.html')