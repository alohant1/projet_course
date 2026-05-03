from cProfile import label

from django.core.exceptions import ValidationError
from django.forms.fields import CharField
from django.forms.models import ModelForm
from django import forms

from brick.models import Category, Goods


class CatForm(ModelForm):
    name = forms.CharField(
        label='Название категории'
    )
    content = forms.CharField(
        label='Описание категории'
    )

    def clean(self):
        super().clean()
        errors = {}
        name = self.cleaned_data['name']
        if len(name) < 5:
            errors['name'] = ValidationError('Слишком короткое название категории')

        if errors:
            raise ValidationError(errors)


    class Meta:
        model = Category
        fields = ('name', 'content')


class GoodsForm(ModelForm):
    name = forms.CharField(
        label='Название товара'
    )
    content = forms.CharField(
        label='Описание товара'
    )

    def clean(self):
        super().clean()
        errors = {}
        if self.cleaned_data['amount'] < 0:
            errors['amount'] = ValidationError('Количество не может быть отрицательным')

        if errors:
            raise ValidationError(errors)


    class Meta:
        model = Goods
        fields = ('name', 'cat', 'content', 'price', 'amount', 'image')


class EmailForm(forms.Form):

    CHOICE = (
        ('Обратная связь', (
            ('Предложения', 'Предложения'),
            ('Предложения о партнёрстве', 'Предложения о партнёрстве'),
        )),
        ('Помощь', (
            ('Ошибка в работе сервиса', 'Ошибка в работе сервиса'),
        )),
        ('Жалобы', (
            ('Жалоба на сотрудника', 'Жалоба на сотрудника'),
        )),
        ('Другое', (
            ('Другое (опишите ниже)', 'Другое (опишите ниже)'),
        )),
    )
    # CHOICE = (
    #     ('Обратная связь', (
    #         ('pp', 'Предложения'),
    #         ('tp', 'Предложения о партнёрстве'),
    #     )),
    #     ('Помощь', (
    #         ('mi', 'Ошибка в работе сервиса'),
    #     )),
    #     ('Жалобы', (
    #         ('co', 'Пожаловаться на сотрудника')
    #     )),
    #     ('Другое', (
    #         ('ot', 'Опишите ошибку ниже')
    #     )),
    # )

    email = forms.CharField(max_length=100, label='Ваш имейл')
    name = forms.CharField(max_length=60, label='Ваше имя')
    reason = forms.ChoiceField(choices=CHOICE, label='Причина обращения')
    content = forms.CharField(widget=forms.Textarea, label='Описание')
