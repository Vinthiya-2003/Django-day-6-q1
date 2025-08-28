from django.shortcuts import render, get_object_or_404
from .models import Book, Author, Category

def book_list(request):
    q = request.GET.get("q", "")
    books = Book.objects.all().select_related("author").prefetch_related("categories")
    if q:
        books = books.filter(title__icontains=q)
    return render(request, "store/book_list.html", {"books": books, "q": q})

def book_detail(request, pk):
    book = get_object_or_404(Book.objects.select_related("author").prefetch_related("categories"), pk=pk)
    return render(request, "store/book_detail.html", {"book": book})

def author_list(request):
    authors = Author.objects.all()
    return render(request, "store/author_list.html", {"authors": authors})

def author_detail(request, pk):
    author = get_object_or_404(Author, pk=pk)
    books = author.books.all().prefetch_related("categories")
    return render(request, "store/author_detail.html", {"author": author, "books": books})

def category_list(request):
    categories = Category.objects.all()
    return render(request, "store/category_list.html", {"categories": categories})

def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    books = category.books.all().select_related("author")
    return render(request, "store/category_detail.html", {"category": category, "books": books})
