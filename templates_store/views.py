# templates_store/views.py
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import InvoiceTemplate

@login_required
def template_list(request):
    templates = InvoiceTemplate.objects.filter(is_active=True)
    return render(request, 'templates_store/list.html', {'templates': templates})