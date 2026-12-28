from django.db.models import Avg, Count, F, Q

from .models import Category, Document


# 1. Retrieve all documents
def all_documents():
    return Document.objects.all()


# 2. Retrieve published documents
def published_documents():
    return Document.objects.filter(is_published=True)


# 3. Retrieve unpublished documents
def unpublished_documents():
    return Document.objects.filter(is_published=False)


# 4. Find Django documents by title
def django_documents():
    return Document.objects.filter(title__icontains="Django")


# 5. Retrieve the latest 10 documents
def latest_documents():
    return Document.objects.order_by("-created_at")[:10]


# 6. Find documents with more than 100 views
def popular_documents():
    return Document.objects.filter(views__gt=100)


# 7. Find documents in a specific category
def documents_by_category(category_name):
    return Document.objects.filter(category__name=category_name)


# 8. Find documents with zero views
def zero_view_documents():
    return Document.objects.filter(views=0)


# 9. Count published documents
def published_count():
    return Document.objects.filter(is_published=True).count()


# 10. Find categories with more than 5 documents
def categories_with_many_documents():
    return Category.objects.annotate(
        document_count=Count("documents")
    ).filter(document_count__gt=5)


# 11. Search titles OR bodies using Q
def search_documents(keyword):
    return Document.objects.filter(
        Q(title__icontains=keyword)
        | Q(body__icontains=keyword)
    )


# 12. Increment document views using F
def increment_views(document_id):
    return Document.objects.filter(pk=document_id).update(
        views=F("views") + 1
    )


# 13. Calculate total documents and average views
def document_statistics():
    return Document.objects.aggregate(
        total_documents=Count("id"),
        average_views=Avg("views"),
    )


# 14. Count documents in each category
def category_statistics():
    return Category.objects.annotate(
        document_count=Count("documents")
    )