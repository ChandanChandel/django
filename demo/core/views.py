from django.shortcuts import render

# Create your views here.
def home(request):

    skills = ["Python", "Django", "SQL", "HTML", "CSS"]

    context = {
        "skills": skills
    }

    return render(request, "core/home.html", context)