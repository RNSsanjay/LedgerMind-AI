import json

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .analyzer import analyze_document
from .forms import BusinessDocumentForm
from .models import BusinessDocument


@login_required
def home(request):
    docs = BusinessDocument.objects.all()[:40]
    return render(request, "documents/home.html", {"documents": docs})


@login_required
def upload(request):
    form = BusinessDocumentForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        doc = form.save()
        return redirect("documents_analyze", pk=doc.pk)
    return render(request, "documents/upload.html", {"form": form, "title": "Upload Document"})


@login_required
def analyze(request, pk):
    doc = get_object_or_404(BusinessDocument, pk=pk)
    error = None

    if request.method == "POST" or not doc.ai_summary:
        result = analyze_document(doc)
        error = result.get("error")
        if not error:
            doc.ai_summary = result.get("response", "")
            doc.extracted_data = result.get("extractions") or {}
            doc.save(update_fields=["ai_summary", "extracted_data"])

    extractions_json = json.dumps(doc.extracted_data or {}, indent=2, ensure_ascii=False)
    return render(
        request,
        "documents/analyze.html",
        {
            "document": doc,
            "error": error,
            "extractions_json": extractions_json,
        },
    )
