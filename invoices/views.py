# invoices/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from .models import Client, Invoice, InvoiceItem
from .forms import ClientForm, InvoiceForm, InvoiceItemForm
from django.http import HttpResponse
from django.template.loader import render_to_string
from weasyprint import HTML
import tempfile
import os
from django.utils import timezone
from django.contrib import messages

# ---------- CLIENTS ----------

@login_required
def client_list(request):
    clients = Client.objects.filter(user=request.user)
    return render(request, 'invoices/client_list.html', {'clients': clients})


@login_required
def client_create(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save(commit=False)
            client.user = request.user
            client.save()
            messages.success(request, "Client created successfully.")
            return redirect('invoices:client_list')
    else:
        form = ClientForm()
    return render(request, 'invoices/client_form.html', {'form': form, 'action': 'Create'})


@login_required
def client_update(request, pk):
    client = get_object_or_404(Client, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            messages.success(request, "Client updated successfully.")
            return redirect('invoices:client_list')
    else:
        form = ClientForm(instance=client)
    return render(request, 'invoices/client_form.html', {'form': form, 'action': 'Update'})


@login_required
def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk, user=request.user)
    if request.method == 'POST':
        client.delete()
        messages.success(request, "Client deleted.")
        return redirect('invoices:client_list')
    return render(request, 'invoices/client_confirm_delete.html', {'client': client})


# ---------- INVOICES ----------

@login_required
def invoice_list(request):
    invoices = Invoice.objects.filter(user=request.user).select_related('client')
    return render(request, 'invoices/invoice_list.html', {'invoices': invoices})


@login_required
def invoice_create(request):
    # 1. ANGALIA KIKOMO (LIMIT)
    if not request.user.profile.is_premium:
        # Hesabu invoices zilizoundwa mwezi huu
        now = timezone.now()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        invoices_this_month = Invoice.objects.filter(
            user=request.user,
            created_at__gte=start_of_month
        ).count()
        
        if invoices_this_month >= 5:
            messages.error(request, "Limit reached! Free plan allows only 5 invoices per month. Please upgrade to Premium.")
            return redirect('billing:plans')

    # 2. KAMA HANA KIKOMO AU NI PREMIUM, ENDELEA KAMA KAWAIDA
    if request.method == 'POST':
        form = InvoiceForm(request.POST, user=request.user)
        if form.is_valid():
            with transaction.atomic():
                invoice = form.save(commit=False)
                invoice.user = request.user
                invoice.save()

                descriptions = request.POST.getlist('description[]')
                quantities = request.POST.getlist('quantity[]')
                prices = request.POST.getlist('unit_price[]')

                for desc, qty, price in zip(descriptions, quantities, prices):
                    if desc and qty and price:
                        InvoiceItem.objects.create(
                            invoice=invoice,
                            description=desc,
                            quantity=qty,
                            unit_price=price,
                        )

            messages.success(request, f"Invoice {invoice.invoice_number} created.")
            return redirect('invoices:detail', pk=invoice.pk)
    else:
        form = InvoiceForm(user=request.user)

    return render(request, 'invoices/invoice_form.html', {
        'form': form,
        'action': 'Create',
        'item_form': InvoiceItemForm(),
    })

@login_required
def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk, user=request.user)
    return render(request, 'invoices/invoice_detail.html', {'invoice': invoice})


@login_required
def invoice_delete(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk, user=request.user)
    if request.method == 'POST':
        invoice.delete()
        messages.success(request, "Invoice deleted.")
        return redirect('invoices:list')
    return render(request, 'invoices/invoice_confirm_delete.html', {'invoice': invoice})

@login_required
def invoice_pdf(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk, user=request.user)
    
    # Chagua template kulingana na plan ya mtumiaji
    template_name = 'invoices/pdf_template.html' # Default (Free)
    
    # Kama amechagua premium NA ni premium kikweli
    if invoice.template_used == 'premium' and request.user.profile.is_premium:
        template_name = 'invoices/pdf_premium.html'
        
    html_string = render_to_string(template_name, {'invoice': invoice})
    pdf_file = HTML(string=html_string).write_pdf()
    
    response = HttpResponse(pdf_file, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="Invoice_{invoice.invoice_number}.pdf"'
    return response