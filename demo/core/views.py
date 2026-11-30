from django.shortcuts import render

# Create your views here.
def home(request):

    name = "Chandan"
    marks = 78

    context = {
        "name": name,
        "marks": marks
    }

    return render(request, "core/home.html", context)