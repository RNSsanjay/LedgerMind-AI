from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ScrapDealForm, ScrapGradeForm
from .models import ScrapDeal, ScrapGrade


@login_required
def home(request):
    grades = ScrapGrade.objects.all()
    deals = ScrapDeal.objects.select_related("grade")[:25]
    return render(
        request,
        "scrap/home.html",
        {"grades": grades, "deals": deals},
    )


@login_required
def grade_create(request):
    form = ScrapGradeForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("scrap_home")
    return render(request, "scrap/grade_form.html", {"form": form, "title": "New Scrap Grade"})


@login_required
def deal_create(request):
    form = ScrapDealForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("scrap_home")
    return render(request, "scrap/deal_form.html", {"form": form, "title": "New Scrap Deal"})
