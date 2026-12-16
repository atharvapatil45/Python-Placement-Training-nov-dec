
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Sum, Avg, Max, Min, Count
from django.contrib import messages
from rest_framework import viewsets
from .models import Book
from .serializers import BookSerializer


# DRF API ViewSet
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by('-id')
    serializer_class = BookSerializer


# 1. GET: List, Search, Sort & SQL Aggregations
def book_list(request):
    query = request.GET.get("q", "").strip()
    sort_by = request.GET.get("sort", "-id")

    books = Book.objects.all()
    if query:
        books = books.filter(
            Q(name__icontains=query)
            | Q(author__icontains=query)
            | Q(publisher__icontains=query)
        )

    allowed_sorts = ["price", "-price", "publishing_yr", "-publishing_yr", "name", "-id"]
    if sort_by in allowed_sorts:
        books = books.order_by(sort_by)

    stats = Book.objects.aggregate(
        total_books=Count("id"),
        total_value=Sum("price"),
        avg_price=Avg("price"),
        max_price=Max("price"),
        min_price=Min("price"),
    )

    return render(request, "BooksInfo/book_list.html", {
        "books": books,
        "stats": stats,
        "query": query,
        "sort_by": sort_by,
    })


# 2. POST: Add a New Book
def book_add(request):
    if request.method == "POST":
        Book.objects.create(
            name=request.POST.get("name"),
            author=request.POST.get("author"),
            publisher=request.POST.get("publisher"),
            publishing_yr=int(request.POST.get("publishing_yr")),
            price=int(request.POST.get("price")),
        )
        messages.success(request, "Book added successfully!")
        return redirect("book_list")

    return render(request, "BooksInfo/book_add.html")


# 3. UPDATE: Edit an Existing Book
def book_edit(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        book.name = request.POST.get("name")
        book.author = request.POST.get("author")
        book.publisher = request.POST.get("publisher")
        book.publishing_yr = int(request.POST.get("publishing_yr"))
        book.price = int(request.POST.get("price"))
        book.save()
        messages.success(request, f"Updated '{book.name}'!")
        return redirect("book_list")

    return render(request, "BooksInfo/book_edit.html", {"book": book})


# 4. DELETE: Confirm & Delete a Book
def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        book.delete()
        messages.success(request, "Book deleted.")
        return redirect("book_list")

    return render(request, "BooksInfo/book_delete.html", {"book": book})