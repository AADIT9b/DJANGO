from django.shortcuts import render
from .models import Student

def passed_students(request):
    students = Student.objects.filter(marks__gt=50)
    return render(request, 'myapp/passed_students.html', {'students': students})
