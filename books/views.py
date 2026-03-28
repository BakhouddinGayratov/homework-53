from django.shortcuts import get_object_or_404, redirect,render

from .models import Book,Category

from .forms import CategoryForm

# Create your views here.





def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})





def category_create(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'category_form.html', {'form': form})



def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category_list.html', {'categories': categories})



def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if form.is_valid():
        form.save()
        return redirect('category_list')
    return render(request, 'category_form.html', {'form': form})



def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":
        category.delete()

    return redirect('category_list')


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    books = category.books.all()

    return render(request, 'category_detail.html', {
        'category': category,
        'books': books
    })
