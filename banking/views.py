from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import BankAccountForm, BankTransactionForm
from .models import BankAccount, BankTransaction


@login_required
def home(request):
    accounts = BankAccount.objects.prefetch_related("transactions")
    transactions = BankTransaction.objects.select_related("account")[:25]
    return render(
        request,
        "banking/home.html",
        {"accounts": accounts, "transactions": transactions},
    )


@login_required
def account_create(request):
    form = BankAccountForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("banking_home")
    return render(request, "banking/account_form.html", {"form": form, "title": "New Bank Account"})


@login_required
def transaction_create(request):
    form = BankTransactionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("banking_home")
    return render(request, "banking/transaction_form.html", {"form": form, "title": "New Transaction"})
