
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction

from documents.models import Category, Tag, Document


class Command(BaseCommand):
    help = "Generate sample data for the Knowledge Base project"

    @transaction.atomic
    def handle(self, *args, **options):

        User = get_user_model()

        # 1. Create categories
        category_names = [
            "Python",
            "Django",
            "PostgreSQL",
            "APIs",
            "Backend Development",
        ]

        categories = []

        for name in category_names:
            category, created = Category.objects.get_or_create(
                name=name
            )
            categories.append(category)

        self.stdout.write("Categories created or checked.")

        # 2. Create tags
        tag_names = [
            "Python",
            "Django",
            "PostgreSQL",
            "Backend",
            "API",
            "REST",
            "ORM",
            "Database",
            "Programming",
            "Web Development",
        ]

        tags = []

        for name in tag_names:
            tag, created = Tag.objects.get_or_create(
                name=name
            )
            tags.append(tag)

        self.stdout.write("Tags created or checked.")

        # 3. Create five authors
        authors = []

        for number in range(1, 6):
            username = f"seed_author_{number}"

            author, created = User.objects.get_or_create(
                username=username,
                defaults={
                    "email": f"{username}@example.com"
                }
            )

            authors.append(author)

        self.stdout.write("Authors created or checked.")

        # 4. Create documents until we have 1,000
        current_count = Document.objects.count()
        documents_needed = max(0, 1000 - current_count)

        for number in range(1, documents_needed + 1):

            category = categories[number % len(categories)]
            author = authors[number % len(authors)]

            document, created = Document.objects.get_or_create(
                slug=f"seed-document-{number:04d}",
                defaults={
                    "title": f"Knowledge Base Document {number}",
                    "body": (
                        f"This is sample document number {number}. "
                        "It explains Python, Django, databases, "
                        "backend development, and APIs."
                    ),
                    "author": author,
                    "category": category,
                    "is_published": number % 2 == 0,
                    "views": (number * 10) % 250,
                }
            )

            document.tags.set([
                tags[number % len(tags)],
                tags[(number + 1) % len(tags)],
            ])

        self.stdout.write(
            self.style.SUCCESS(
                "Database seeding completed successfully!"
            )
        )

        self.stdout.write(f"Categories: {Category.objects.count()}")
        self.stdout.write(f"Tags: {Tag.objects.count()}")
        self.stdout.write(f"Documents: {Document.objects.count()}")
        self.stdout.write(f"Authors: {User.objects.count()}")
