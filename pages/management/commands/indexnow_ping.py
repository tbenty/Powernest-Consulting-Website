import json
from urllib import request, error
from django.core.management.base import BaseCommand, CommandError
from django.conf import settings
from django.urls import reverse

INDEXNOW_ENDPOINT = "https://api.indexnow.org/IndexNow"


class Command(BaseCommand):
    help = "Ping IndexNow with a list of important site URLs to (re)index."

    def add_arguments(self, parser):
        parser.add_argument(
            "--host",
            default="www.powernestconsulting.com",
            help="Public host used for absolute URLs (default: www.powernestconsulting.com)",
        )

    def handle(self, *args, **opts):
        key = getattr(settings, "INDEXNOW_KEY", "").strip()
        if not key:
            raise CommandError("INDEXNOW_KEY is not set in settings / env")

        host = opts["--host"].strip()
        scheme = "https"

        named_routes = [
            'home', 'about', 'services', 'services_compare',
            'services_package_infinity', 'services_package_ultimate',
            'services_package_soar', 'services_package_flight',
            'services_transfer_packages', 'reviews', 'colleges_visited', 'contact',
        ]

        urls = []
        for name in named_routes:
            try:
                urls.append(f"{scheme}://{host}{reverse(name)}")
            except Exception:
                pass

        payload = {
            "host": host,
            "key": key,
            "urlList": urls,
        }

        data = json.dumps(payload).encode("utf-8")
        req = request.Request(
            INDEXNOW_ENDPOINT,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with request.urlopen(req, timeout=15) as resp:
                code = resp.getcode()
                self.stdout.write(self.style.SUCCESS(
                    f"IndexNow responded with HTTP {code}"))
        except error.HTTPError as e:
            raise CommandError(f"IndexNow HTTP error {e.code}: {e.reason}")
        except Exception as e:
            raise CommandError(f"IndexNow request failed: {e}")
