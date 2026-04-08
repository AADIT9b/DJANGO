from django.shortcuts import render, redirect

# First view (will redirect)
def first_view(request):
    return redirect('second')

# Second view (target page)
def second_view(request):
    return render(request, 'myapp/second.html')
