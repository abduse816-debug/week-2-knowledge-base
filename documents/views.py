from django.shortcuts import render
from .models import Document


def document_list(request):
    documents = Document.objects.all().order_by("-created_at")[:10]

    return render(request, "documents/list.html", {
        "documents": documents
    })


def optimized_document_list(request):
    documents = (
        Document.objects
        .select_related("author", "category")
        .prefetch_related("tags")
        .order_by("-created_at")[:10]
    )

    return render(request, "documents/list.html", {
        "documents": documents
    })