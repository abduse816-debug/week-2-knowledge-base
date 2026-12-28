from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from documents.models import Category, Tag, Document


class Command(BaseCommand):
    help = "Generate sample knowledge base data"

    def handle(self, *args, **options):
        User = get_user_model()

        category_names = [
            "Python", "Django", "PostgreSQL", "APIs", "Testing"
        ]

        tag_names = [
            "python", "django", "sql", "database", "api",
            "testing", "models", "orm", "backend", "tutorial"
        ]

        categories = [
            Category.objects.get_or_create(name=name)[0]
            for name in category_names
        ]

        tags = [
            Tag.objects.get_or_create(name=name)[0]
            for name in tag_names
        ]

        authors = [
            User.objects.get_or_create(username=f"sample_author_{i}")[0]
            for i in range(1, 6)
        ]

        topics = [
            "Getting Started", "Core Concepts",
            "Practical Examples", "Common Patterns"
        ]

        created_count = 0

        for i in range(1000):
            category = categories[i % len(categories)]
            topic = topics[(i // len(categories)) % len(topics)]

            document, created = Document.objects.get_or_create(
                slug=f"week2-sample-{i + 1}",
                defaults={
                    "title": f"{category.name}: {topic} {i + 1}",
                    "body": (
                        f"This guide covers {topic.lower()} "
                        f"in {category.name}."
                    ),
                    "author": authors[i % len(authors)],
                    "category": category,
                    "is_published": i % 4 != 0,
                    "views": (i * 7) % 500,
                },
            )

            if created:
                document.tags.set([
                    tags[i % len(tags)],
                    tags[(i + 1) % len(tags)],
                ])
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Created {created_count} sample documents."
            )
        )