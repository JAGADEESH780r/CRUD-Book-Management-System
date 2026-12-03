from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm, PriceForm

# CREATE
def add_book(request):
    form = BookForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_list')

    return render(request, 'form.html', {'form': form})


# READ
def book_list(request):
    books = Book.objects.all()
    return render(request, 'books.html', {'books': books})


# UPDATE
def update_book(request, id):
    book = get_object_or_404(Book, id=id)
    form = PriceForm(request.POST or None, instance=book)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_list')

    return render(request, 'form.html', {'form': form})


# DELETE
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()

    return redirect('book_list')
