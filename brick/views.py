from django.core.mail import EmailMultiAlternatives
from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView

from brick.forms import CatForm, GoodsForm, EmailForm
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
    goods = Goods.objects.filter(cat_id=cat_id)
    current_cat = Category.objects.get(pk=cat_id)

    context = {'goods': goods, 'current_cat': current_cat}
    return render(request, 'by_cats.html', context)


class CreateCat(CreateView):
    template_name = 'create_cat.html'
    form_class = CatForm
    success_url = '/'


class CreateGoods(CreateView):
    template_name = 'create_goods.html'
    form_class = GoodsForm
    success_url = '/'


class GoodsView(DetailView):
    model = Goods



class GoodsUpdate(UpdateView):
    model = Goods
    template_name = 'update_good.html'
    form_class = GoodsForm
    success_url = '/'


class GoodsDelete(DeleteView):
    model = Goods
    success_url = '/{cat_id}/'


def send_email(request):
    if request.method == 'POST':
        form = EmailForm(request.POST)
        if form.is_valid():

            ### Формирование
            email = form.cleaned_data['email']
            name = form.cleaned_data['name']
            reason = form.cleaned_data['reason']
            content = form.cleaned_data['content']
            context = {'email': email, 'name': name,'reason': reason, 'content': content}
            s = render_to_string('email/feedback_email.html', context)

            ### Отправка имейла
            em = EmailMultiAlternatives(subject='Brick email', to=[email])
            em.attach_alternative(s, 'text/html')
            em.send()

            return HttpResponse('Имейл отправлен')
    else:
        form = EmailForm()
    context = {'form': form}
    return render(request, 'email/send_email.html', context)

