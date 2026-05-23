"""Smoke-test all app URLs and AI API endpoints."""

import json

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.test import Client
from django.urls import get_resolver


class Command(BaseCommand):
    help = "Test pages and APIs return expected status codes"

    def handle(self, *args, **options):
        User = get_user_model()
        client = Client()
        errors = []

        user, created = User.objects.get_or_create(
            username="_smoke_test",
            defaults={"password": "testpass123"},
        )
        if created:
            user.set_password("testpass123")
            user.save()

        client.login(username="_smoke_test", password="testpass123")

        anon = Client()
        for path in ("/login/", "/register/"):
            resp = anon.get(path)
            if resp.status_code != 200:
                errors.append(f"GET {path} (anon) -> {resp.status_code}")

        page_urls = [
            "/",
            "/login/",
            "/register/",
            "/accounting/",
            "/accounting/accounts/new/",
            "/accounting/entries/new/",
            "/banking/",
            "/banking/accounts/new/",
            "/banking/transactions/new/",
            "/gst/",
            "/gst/invoices/new/",
            "/inventory/",
            "/inventory/products/new/",
            "/inventory/movements/new/",
            "/scrap/",
            "/scrap/grades/new/",
            "/scrap/deals/new/",
            "/documents/",
            "/documents/upload/",
            "/ai/",
        ]

        self.stdout.write("Page routes:")
        for path in page_urls:
            try:
                resp = client.get(path, follow=False)
                ok = resp.status_code in (200, 302, 404)
                status = "OK" if ok else "FAIL"
                if not ok:
                    errors.append(f"GET {path} -> {resp.status_code}")
                self.stdout.write(f"  [{status}] {path} -> {resp.status_code}")
            except Exception as e:
                errors.append(f"GET {path} -> {e}")
                self.stdout.write(self.style.ERROR(f"  [FAIL] {path} -> {e}"))

        api_payloads = [
            ("/ai/api/chat/", {"prompt": "Hello", "module": "general"}),
            ("/ai/api/agent/", {"agent_id": "banker", "message": "Status report"}),
            ("/ai/api/workflow/", {"workflow_id": "inventory_reorder", "business_data": ""}),
        ]

        self.stdout.write("\nAPI routes:")
        for path, body in api_payloads:
            try:
                resp = client.post(
                    path,
                    data=json.dumps(body),
                    content_type="application/json",
                )
                ok = resp.status_code in (200, 502, 503)
                status = "OK" if ok else "FAIL"
                if not ok:
                    errors.append(f"POST {path} -> {resp.status_code}")
                self.stdout.write(f"  [{status}] {path} -> {resp.status_code}")
            except Exception as e:
                errors.append(f"POST {path} -> {e}")
                self.stdout.write(self.style.ERROR(f"  [FAIL] {path} -> {e}"))

        if errors:
            self.stderr.write(self.style.ERROR(f"\n{len(errors)} error(s):"))
            for err in errors:
                self.stderr.write(f"  - {err}")
            raise SystemExit(1)

        self.stdout.write(self.style.SUCCESS("\nAll smoke tests passed."))
