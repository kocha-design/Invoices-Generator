# templates_store/urls.py
from django.urls import path
from . import views

app_name = 'templates_store'

urlpatterns = [
    path('', views.template_list, name='list'),
]