
from django.contrib.postgres.indexes import GinIndex
from django.contrib.postgres.search import SearchVector
from django.contrib.postgres.fields import ArrayField
from django.db import models
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Document(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    body = models.TextField()

    # Optional Challenge 1: JSONField
    metadata = models.JSONField(default=dict, blank=True)

    # Optional Challenge 2: ArrayField
    keywords = ArrayField(
        models.CharField(max_length=50),
        default=list,
        blank=True
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="documents"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="documents"
    )

    tags = models.ManyToManyField(
        Tag,
        related_name="documents",
        blank=True
    )

    is_published = models.BooleanField(default=False)
    views = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

        # Optional Challenge 4: PostgreSQL GIN Index
        indexes = [
            GinIndex(
                SearchVector("title", "body", config="english"),
                name="document_search_gin",
            ),
        ]

        # Optional Challenge 5: CheckConstraint
               # Optional Challenges 5 and 6
        constraints = [
            models.CheckConstraint(
                condition=models.Q(views__gte=0),
                name="document_views_non_negative",
            ),

            models.UniqueConstraint(
                fields=["author", "title"],
                name="unique_document_title_per_author",
            ),
        ]

    def __str__(self):
        return self.title
