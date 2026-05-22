from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AccountForm, JournalEntryForm
from .models import Account, JournalEntry


@login_required
def home(request):
    accounts = Account.objects.all()
    entries = JournalEntry.objects.select_related("account")[:20]
    return render(
        request,
        "accounting/home.html",
        {"accounts": accounts, "entries": entries},
    )


@login_required
def account_create(request):
    form = AccountForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("accounting_home")
    return render(request, "accounting/account_form.html", {"form": form, "title": "New Account"})


@login_required
def entry_create(request):
    form = JournalEntryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("accounting_home")
    return render(request, "accounting/entry_form.html", {"form": form, "title": "New Journal Entry"})


@login_required
def account_detail(request, pk):
    account = get_object_or_404(Account, pk=pk)
    entries = account.entries.all()[:50]
    return render(
        request,
        "accounting/account_detail.html",
        {"account": account, "entries": entries},
    )
