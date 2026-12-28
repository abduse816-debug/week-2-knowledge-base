from django.urls import path
from . import views

app_name = "documents"

urlpatterns = [
    path("", views.document_list, name="list"),
    path("optimized/", views.optimized_document_list, name="optimized"),
]
