from django.shortcuts import render

# Create your views here.

def students_view(request):
    data ={
        'name': 'Vikky Verma',
        'course': 'Computer Science'
    }
    return render(request, 'myapp/student.html', data)