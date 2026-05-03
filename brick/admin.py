from django.contrib import admin
from django.db import models
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from unfold.admin import ModelAdmin
from unfold.contrib.forms.widgets import WysiwygWidget

from brick.models import Goods, Category


@admin.register(Goods)
class GoodsAdmin(ModelAdmin):
    list_display = ('name', 'cat', 'get_content', 'price', 'amount', 'created', 'get_image', 'is_bestseller')

    list_editable = ('price', 'amount', 'is_bestseller')

    search_fields = ('name', 'cat')
    search_help_text = 'Искать по названию или категории товара'

    formfield_overrides = {
        models.TextField: {
            'widget': WysiwygWidget
        }
    }

    def get_content(self, obj):
        return mark_safe(obj.content)


    def get_image(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" max-height: 50px; max-width: 50px />')
        return 'Нет изображения'

    get_image.short_description = 'Изображение'


admin.site.register(Category)
