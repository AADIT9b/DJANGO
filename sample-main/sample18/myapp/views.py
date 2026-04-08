from django.shortcuts import render, get_object_or_404, redirect
from .models import Student
from .forms import StudentForm

# Display all students
def student_list(request):
    students = Student.objects.all()
    return render(request, 'myapp/student_list.html', {'students': students})


# Update student
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'myapp/update_student.html', {'form': form})