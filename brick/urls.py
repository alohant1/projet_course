from django.contrib import admin

from django.urls import path, include

from brick.views import index, left_sidebar, right_sidebar, no_sidebar, by_category

app_name = 'brick'

urlpatterns = [
    path('', index, name='index'),
    path('left-sidebar/', left_sidebar, name='left-sidebar'),
    path('right-sidebar/', right_sidebar, name='right-sidebar'),
    path('no-sidebar/', no_sidebar, name='no-sidebar'),

    path('category/<int:cat_id>', by_category, name='by_category')
]


