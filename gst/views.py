from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import redirect, render

from .forms import GSTInvoiceForm
from .models import GSTInvoice


@login_required
def home(request):
    invoices = GSTInvoice.objects.all()[:30]
    totals = GSTInvoice.objects.aggregate(
        taxable=Sum("taxable_value"),
        cgst=Sum("cgst"),
        sgst=Sum("sgst"),
        igst=Sum("igst"),
    )
    return render(
        request,
        "gst/home.html",
        {"invoices": invoices, "totals": totals},
    )


@login_required
def invoice_create(request):
    form = GSTInvoiceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("gst_home")
    return render(request, "gst/invoice_form.html", {"form": form, "title": "New GST Invoice"})
