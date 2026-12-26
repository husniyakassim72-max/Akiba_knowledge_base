from django.db.models import Q, F, Count, Avg
from documents.models import Document, Category
# 1. Retrieve all documents
all_documents = Document.objects.all()


# 2. Retrieve published documents
published_documents = Document.objects.filter(is_published=True)


# 3. Retrieve unpublished documents
unpublished_documents = Document.objects.filter(is_published=False)

# 4. Find documents containing "Django" in the title
django_documents = Document.objects.filter(
    title__icontains="Django"
)


# 5. Retrieve the latest 10 documents
latest_documents = Document.objects.all()[:10]


# 6. Retrieve documents with more than 100 views
popular_documents = Document.objects.filter(
    views__gt=100
)
# 7. Retrieve documents belonging to the Python category
python_category = Category.objects.get(name="Python")

python_documents = Document.objects.filter(
    category=python_category
)


# 8. Retrieve documents with zero views
zero_view_documents = Document.objects.filter(views=0)


# 9. Count published documents
published_count = Document.objects.filter(
    is_published=True
).count()


# 10. Find categories containing more than 5 documents
categories_with_many_documents = Category.objects.annotate(
    document_count=Count("documents")
).filter(document_count__gt=5)
# 11. Search documents by title OR body
search_results = Document.objects.filter(
    Q(title__icontains="Django") |
    Q(body__icontains="Django")
)


# 12. Increment document views safely
def increment_document_views(document_id):
    Document.objects.filter(pk=document_id).update(
        views=F("views") + 1
    )


# 13. Calculate total documents and average views
document_statistics = Document.objects.aggregate(
    total_documents=Count("id"),
    average_views=Avg("views")
)


# 14. Count documents in each category
category_statistics = Category.objects.annotate(
    document_count=Count("documents")
)