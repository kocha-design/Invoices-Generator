# billing/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import SubscriptionPlan, Payment

@login_required
def plans_view(request):
    plans = SubscriptionPlan.objects.filter(is_active=True)
    return render(request, 'billing/plans.html', {'plans': plans})


@login_required
def checkout_view(request, plan_id):
    plan = get_object_or_404(SubscriptionPlan, id=plan_id, is_active=True)
    
    if request.method == 'POST':
        # Hapa ndipo tungeunganisha Flutterwave/Stripe. Kwa sasa tunafanya Mock Payment.
        # Tunatengeneza Payment record mpya
        payment = Payment.objects.create(
            user=request.user,
            plan=plan,
            amount=plan.price,
            currency=plan.currency,
            status='completed', # Tunaiweka completed moja kwa moja kwa ajili ya majaribio
            provider='Mock',
            paid_at=timezone.now()
        )
        
        # Tunasasisha Profile ya mtumiaji
        profile = request.user.profile
        profile.plan = 'monthly' if plan.duration_days <= 30 else 'yearly'
        profile.plan_expires_at = timezone.now() + timedelta(days=plan.duration_days)
        profile.save()
        
        messages.success(request, f"Payment successful! You are now on the {plan.name} plan.")
        return redirect('accounts:dashboard')
        
    return render(request, 'billing/checkout.html', {'plan': plan})