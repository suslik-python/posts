from django.shortcuts import redirect, render
from .forms import PostForm
from .models import Post # Не забываем импорт модели

def main_page(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect("main_page")
    else:
        form = PostForm()
    
    # Получаем все товары из базы данных (новые сверху)
    products = Post.objects.all().order_by('-id') 

    context = {
        'form': form,
        'products': products # Передаем список в HTML
    }

    return render(request, 'index.html', context)