
from rest_framework import serializers
from .models import Category, Tag, Document


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']


class TagSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tag
        fields = ['id', 'name']
        read_only_fields = ['id']


class DocumentSerializer(serializers.ModelSerializer):

    body = serializers.CharField(
        allow_blank=True,
        required=False
    )

    # Field-level validation for title
    def validate_title(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError(
                "Title must contain at least 5 characters."
            )

        return value

    # Object-level validation
    def validate(self, attrs):
        is_published = attrs.get(
            'is_published',
            getattr(self.instance, 'is_published', False)
        )

        body = attrs.get(
            'body',
            getattr(self.instance, 'body', '')
        )

        if is_published and not body.strip():
            raise serializers.ValidationError({
                'body': 'Body is required when publishing.'
            })

        return attrs

    class Meta:
        model = Document

        fields = [
            'id',
            'title',
            'slug',
            'body',
            'metadata',
            'keywords',
            'author',
            'category',
            'tags',
            'is_published',
            'views',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'author',
            'created_at',
            'updated_at',
        ]
