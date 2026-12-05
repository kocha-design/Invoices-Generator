# templates_store/admin.py
from django.contrib import admin
from .models import InvoiceTemplate

@admin.register(InvoiceTemplate)
class InvoiceTemplateAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'tier', 'is_active')
    list_filter = ('tier', 'is_active')
    prepopulated_fields = {'slug': ('name',)}