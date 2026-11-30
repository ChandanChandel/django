from django.shortcuts import render

# Create your views here.
def home(request):

    name = "Chandan"
    marks = 82
    subjects = ["Python", "DBMS", "Networking", "Maths"]
    
    context = {
        "name": name,
        "marks": marks,
        "subjects": subjects
    }

    return render(request, "core/home.html", context)