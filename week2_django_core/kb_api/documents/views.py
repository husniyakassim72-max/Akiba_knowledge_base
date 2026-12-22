
from django.http import JsonResponse
from django.db import connection
from django.test.utils import CaptureQueriesContext

from .models import Document


# 1. Unoptimized view
def unoptimized_documents(request):

    with CaptureQueriesContext(connection) as queries:

        documents = list(Document.objects.all()[:100])

        data = []

        for document in documents:
            data.append({
                "title": document.title,
                "author": document.author.username,
                "category": (
                    document.category.name
                    if document.category else None
                ),
  "tags": [
    tag.name for tag in document.tags.all()
],
            })

    return JsonResponse({
        "optimization": "Unoptimized",
        "total_documents": len(data),
        "query_count": len(queries),
        "documents": data,
    })


# 2. Optimized view
def optimized_documents(request):

    with CaptureQueriesContext(connection) as queries:

        documents = list(
            Document.objects.select_related(
                "author", "category"
            ).prefetch_related("tags")[:100]
        )

        data = []

        for document in documents:
            data.append({
                "title": document.title,
                "author": document.author.username,
                "category": (
                    document.category.name
                    if document.category else None
                ),
             "tags": [
    tag.name for tag in document.tags.all()
],
            })

    return JsonResponse({
        "optimization": "Optimized",
        "total_documents": len(data),
        "query_count": len(queries),
        "documents": data,
    })
