from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Sum
from django.shortcuts import redirect, render

from accounting.models import JournalEntry
from banking.models import BankAccount
from documents.models import BusinessDocument
from gst.models import GSTInvoice
from inventory.models import Product
from scrap.models import ScrapDeal


class LedgerLoginView(LoginView):
    template_name = "core/login.html"


class LedgerLogoutView(LogoutView):
    next_page = "login"


def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "core/register.html", {"form": form})


@login_required
def dashboard(request):
    stats = {
        "journal_entries": JournalEntry.objects.count(),
        "bank_accounts": BankAccount.objects.count(),
        "gst_invoices": GSTInvoice.objects.count(),
        "products": Product.objects.count(),
        "scrap_deals": ScrapDeal.objects.count(),
        "documents": BusinessDocument.objects.count(),
    }
    recent_journals = JournalEntry.objects.select_related("account")[:5]
    scrap_value = (
        ScrapDeal.objects.aggregate(total=Sum("total_amount"))["total"] or 0
    )
    return render(
        request,
        "core/dashboard.html",
        {
            "stats": stats,
            "recent_journals": recent_journals,
            "scrap_value": scrap_value,
        },
    )
