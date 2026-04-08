from django.shortcuts import render

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # 🔐 Hardcoded credentials
        if username == "admin" and password == "1234":
            return render(request, 'myapp/success.html', {'username': username})
        else:
            return render(request, 'myapp/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'myapp/login.html')