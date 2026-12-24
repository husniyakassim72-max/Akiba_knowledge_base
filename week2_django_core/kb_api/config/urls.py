
"""
URL configuration for kb_api project.
"""
from django.contrib import admin
from django.urls import include, path
from documents import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path(
        'documents/unoptimized/',
        views.unoptimized_documents,
        name='unoptimized_documents'
    ),

    path(
        'documents/optimized/',
        views.optimized_documents,
        name='optimized_documents'
    ),

    path('__debug__/', include('debug_toolbar.urls')),
    path(
    'documents/search/',
    views.search_documents,
    name='search_documents'
),
]
