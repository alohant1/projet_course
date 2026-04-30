from django.shortcuts import render

from brick.models import Goods, Category


def index(request):
    return render(request, 'index.html')

def left_sidebar(request):
    return render(request, 'left-sidebar.html')

def right_sidebar(request):
    return render(request, 'right-sidebar.html')

def no_sidebar(request):
    return render(request, 'no-sidebar.html')


def by_category(request, cat_id):
    goods = Goods.objects.filter(cat=cat_id)
    current_cat = Category.objects.get(pk=cat_id)
    context = {'goods': goods, 'current_category': current_cat}

    return render(request, 'by_cats.html', context)
