
from django.http import JsonResponse
from django.db import connection
from django.test.utils import CaptureQueriesContext
from django.contrib.postgres.search import SearchVector, SearchQuery

from .models import Document
from rest_framework import viewsets
from .models import Document, Category, Tag
from .serializers import DocumentSerializer, CategorySerializer, TagSerializer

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


# 3. PostgreSQL Full-Text Search
def search_documents(request):

    search_term = request.GET.get("q", "")

    if not search_term:
        return JsonResponse({
            "error": "Please provide a search term."
        }, status=400)

    search_vector = SearchVector("title", "body")
    search_query = SearchQuery(search_term)

    documents = Document.objects.annotate(
        search=search_vector
    ).filter(search=search_query)

    data = [
        {
            "title": document.title,
            "body": document.body[:200],
        }
        for document in documents
    ]

    return JsonResponse({
        "search_term": search_term,
        "total_results": len(data),
        "documents": data,
    })
# 4. Category ViewSet
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# 5. Tag ViewSet
class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


# 6. Document ViewSet
class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer# 4. Category ViewSet
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


# 5. Tag ViewSet
class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer


# 6. Document ViewSet
class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer