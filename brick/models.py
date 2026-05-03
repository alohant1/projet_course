from django.core.exceptions import ValidationError
from django.db import models


def validate_16(val):
    if val >= 1000000000:
        raise ValidationError('Поле %(value)s слишком длинное', code='long',
                              params={'value': val})



class Goods(models.Model):
    name = models.CharField(max_length=150, verbose_name='Наименование товара')
    cat = models.ForeignKey('Category', null=True, on_delete=models.PROTECT,
                            verbose_name='Категория')
    content = models.TextField(null=True, blank=True, verbose_name='Описание')
    price = models.IntegerField(verbose_name='Цена', validators=[validate_16],
                                error_messages={'invalid': 'Цена слишком длинная'})
    amount = models.PositiveSmallIntegerField(verbose_name='Количество')
    created = models.DateTimeField(verbose_name='Дата создания', auto_now_add=True)
    image = models.ImageField(null=True, blank=True, verbose_name='Изображения',
                              upload_to='', default=None)
    is_bestseller = models.BooleanField(verbose_name='Бестселлер', default=False)

    def clean(self):
        errors = {}
        if self.price and self.price < 0:
            errors['price'] = ValidationError('Цена не может быть отрицательной')


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['name']


class Category(models.Model):
    name = models.CharField(max_length=50, db_index=True ,verbose_name='Категория')
    content = models.TextField(null=True, blank=True, verbose_name='Описание ')


    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name']
