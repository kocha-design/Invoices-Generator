# billing/views.py
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import SubscriptionPlan

@login_required
def plans_view(request):
    plans = SubscriptionPlan.objects.filter(is_active=True)
    return render(request, 'billing/plans.html', {'plans': plans})