from debug_toolbar.toolbar import debug_toolbar_urls
from django.contrib import admin

from django.urls import path, include

from brick.views import (index, left_sidebar, right_sidebar,
                         no_sidebar, by_category, CreateCat, CreateGoods,
                         GoodsView, GoodsUpdate, GoodsDelete, send_email)

app_name = 'brick'

urlpatterns = [
    path('', index, name='index'),
    path('left-sidebar/', left_sidebar, name='left-sidebar'),
    path('right-sidebar/', right_sidebar, name='right-sidebar'),
    path('no-sidebar/', no_sidebar, name='no-sidebar'),

    path('<int:cat_id>/', by_category, name='by_category'),
    path('createc/', CreateCat.as_view(), name='create_cat'),
    path('createg/', CreateGoods.as_view(), name='create_goods'),

    path('detail/<int:pk>/', GoodsView.as_view(), name='detail'),
    path('update/<int:pk>/', GoodsUpdate.as_view(), name='update_good'),
    path('delete/<int:pk>/', GoodsDelete.as_view(), name='delete_good'),

    path('send_email/', send_email, name='send_email'),
]

urlpatterns += debug_toolbar_urls()


