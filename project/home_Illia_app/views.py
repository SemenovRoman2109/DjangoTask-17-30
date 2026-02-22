from django.shortcuts import render

# Create your views here.
def render_Illia_home(request):
    return render(request = request, template_name = "home_Illia_app/home.html")