from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


# READ and CREATE
def home(request):

    if request.method == "POST":

        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")
        city = request.POST.get("city")

        Student.objects.create(
            name=name,
            age=age,
            email=email,
            city=city
        )

        return redirect('home')

    students = Student.objects.all()

    context = {
        "students": students
    }

    return render(request, "core/home.html", context)


# UPDATE
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        student.name = request.POST.get("name")
        student.age = request.POST.get("age")
        student.email = request.POST.get("email")
        student.city = request.POST.get("city")

        student.save()

        return redirect('home')

    return render(request, "core/edit.html", {
        "student": student
    })


# DELETE
def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == "POST":

        student.delete()

        return redirect('home')

    return render(request, "core/delete.html", {
        "student": student
    })
