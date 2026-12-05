# accounts/admin.py
from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'account_type', 'plan', 'plan_expires_at', 'is_premium')
    list_filter = ('account_type', 'plan')
    search_fields = ('user__username', 'company_name')