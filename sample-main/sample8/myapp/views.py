from django.shortcuts import render
from .models import User

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        User.objects.create(username=username, password=password)

        return render(request, 'myapp/success.html', {'username': username})

    return render(request, 'myapp/signup.html')