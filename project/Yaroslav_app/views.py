from django.shortcuts import render

# Create your views here.
def render_yaroslav(request):
    return render(
        request = request, 
        template_name= "Yaroslav_app/yaroslav.html"
    )