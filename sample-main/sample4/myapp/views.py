from django.shortcuts import render

# Create your views here.
def form_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        
        data ={
            'name': name,
            'email': email
        }
        return render(request, 'myapp/result.html', data)
    return render (request, 'myapp/form.html')