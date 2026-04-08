from django.shortcuts import render, redirect
from .models import Book

# Create your views here.
def add_book(request):
    if request.method =="POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        
        Book.objects.create(title= title, author = author)
        return redirect('book_list')
    return render(request, 'myapp/book_form.html')

def book_list(request):
    books = Book.objects.all()
    return render(request, 'myapp/book_list.html', {'books': books})