# billing/admin.py
from django.contrib import admin
from .models import SubscriptionPlan, Payment

@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'currency', 'duration_days', 'is_active')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('user', 'plan', 'amount', 'status', 'provider', 'created_at')
    list_filter = ('status', 'provider')