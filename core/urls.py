from django.contrib import admin
from django.urls import path
from .views import main_page

urlpatterns = [
    path('admin/', admin.site.register),
    path('', main_page, name='main_page'),
]