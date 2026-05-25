from django.shortcuts import render, redirect
from .models import Student


def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = request.POST['age']

        Student.objects.create(name=name, age=age)

        return redirect('/')

    return render(request, 'student_form.html')


def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.save()

        return redirect('/')

    return render(request, 'student_form.html', {'student': student})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()

    return redirect('/')