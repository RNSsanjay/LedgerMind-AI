from django.core.management.base import BaseCommand

from ledgermind.db import check_mongodb_connection


class Command(BaseCommand):
    help = "Verify MongoDB Atlas connection"

    def handle(self, *args, **options):
        try:
            info = check_mongodb_connection()
            self.stdout.write(self.style.SUCCESS(
                f"MongoDB OK — database '{info['database']}' "
                f"({len(info['collections'])} collections)"
            ))
        except Exception as e:
            self.stderr.write(self.style.ERROR(f"MongoDB connection failed: {e}"))
