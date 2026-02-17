from django.shortcuts import render

# Create your views here.
def render_main(request):
    return render(
        request = request, 
        template_name= "user_app/main.html"
    )