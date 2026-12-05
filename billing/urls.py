# billing/urls.py
from django.urls import path
from . import views

app_name = 'billing'

urlpatterns = [
    path('', views.plans_view, name='plans'),
    path('checkout/<int:plan_id>/', views.checkout_view, name='checkout'),
]