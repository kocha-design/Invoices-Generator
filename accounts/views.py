# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegisterForm, ProfileForm
from django.utils import timezone


def register_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully. Welcome!")
            return redirect('accounts:dashboard')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, "Welcome back!")
            return redirect('accounts:dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('accounts:login')


@login_required
def dashboard_view(request):
    from invoices.models import Invoice, Client
    from billing.models import Payment

    invoices = Invoice.objects.filter(user=request.user)
    clients_count = Client.objects.filter(user=request.user).count()
    now = timezone.now()
    start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    invoices_this_month = invoices.filter(created_at__gte=start_of_month).count()
    remaining_invoices = 5 - invoices_this_month if not request.user.profile.is_premium else "Unlimited"

    stats = {
        'total_invoices': invoices.count(),
        'paid_invoices': invoices.filter(status='paid').count(),
        'draft_invoices': invoices.filter(status='draft').count(),
        'total_clients': clients_count,
    }

    recent_invoices = invoices[:5]
    recent_payments = Payment.objects.filter(user=request.user)[:5]

    return render(request, 'accounts/dashboard.html', {
        'stats': stats,
        'recent_invoices': recent_invoices,
        'recent_payments': recent_payments,
    })


@login_required
def profile_view(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('accounts:profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'accounts/profile.html', {'form': form})