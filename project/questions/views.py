from django.shortcuts import render

# Create your views here.
def render_questions(request):
    return render(
        request = request,
        template_name = "questions/main.html"
    )