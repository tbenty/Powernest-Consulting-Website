from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "DEPRECATED: WebP generation has been removed. This command does nothing."

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING(
            "`generate_webp_static` is deprecated and no longer used."
        ))
