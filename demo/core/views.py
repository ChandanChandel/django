from django.shortcuts import render

# Create your views here.
def home(request):

    greeting = ""

    if request.method == "POST":
        name = request.POST.get("username")

        if name:
            greeting = f"Hello, {name}! Welcome to Django."

    context = {
        "greeting": greeting
    }

    return render(request, "core/home.html", context)