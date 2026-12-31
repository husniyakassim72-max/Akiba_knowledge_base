"""
URL configuration for kb_api project.
"""

from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from documents import views

# Create router
router = DefaultRouter()

# Register ViewSets
router.register('documents', views.DocumentViewSet)
router.register('categories', views.CategoryViewSet)
router.register('tags', views.TagViewSet)


urlpatterns = [
    path('admin/', admin.site.urls),

    # CRUD API endpoints
    path('api/', include(router.urls)),

    # Existing URLs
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

    path(
        'documents/search/',
        views.search_documents,
        name='search_documents'
    ),

    path('__debug__/', include('debug_toolbar.urls')),
]