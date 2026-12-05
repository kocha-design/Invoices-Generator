# invoices/admin.py
from django.contrib import admin
from .models import Client, Invoice, InvoiceItem


class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    extra = 1


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'email', 'phone')
    search_fields = ('name', 'email')


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('invoice_number', 'client', 'user', 'status', 'total', 'issue_date', 'due_date')
    list_filter = ('status', 'template_used')
    search_fields = ('invoice_number', 'client__name')
    inlines = [InvoiceItemInline]