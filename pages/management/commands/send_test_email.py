from django.core.management.base import BaseCommand, CommandError
from django.core.mail import EmailMessage
from django.conf import settings


class Command(BaseCommand):
    help = "Send a test email to the provided recipient and print email backend diagnostics."

    def add_arguments(self, parser):
        parser.add_argument("recipient", type=str,
                            help="Email address to send the test message to")

    def handle(self, *args, **options):
        recipient = options["recipient"].strip()
        if not recipient:
            raise CommandError("Recipient email is required")

        backend = getattr(settings, "EMAIL_BACKEND", "<unset>")
        host = getattr(settings, "EMAIL_HOST", "<unset>")
        port = getattr(settings, "EMAIL_PORT", "<unset>")
        use_tls = getattr(settings, "EMAIL_USE_TLS", False)
        use_ssl = getattr(settings, "EMAIL_USE_SSL", False)
        from_email = getattr(settings, "DEFAULT_FROM_EMAIL", "<unset>")
        user = getattr(settings, "EMAIL_HOST_USER", "<unset>")

        self.stdout.write("Email diagnostics:")
        self.stdout.write(f"  BACKEND: {backend}")
        self.stdout.write(f"  HOST: {host}")
        self.stdout.write(f"  PORT: {port}")
        self.stdout.write(f"  USE_TLS: {use_tls}")
        self.stdout.write(f"  USE_SSL: {use_ssl}")
        self.stdout.write(f"  FROM: {from_email}")
        self.stdout.write(f"  USER: {user}")

        subject = "Powernest: Test email"
        body = "This is a test email from Powernest Consulting's production environment."
        msg = EmailMessage(subject=subject, body=body,
                           from_email=from_email, to=[recipient])

        try:
            sent = msg.send(fail_silently=False)
            if sent:
                self.stdout.write(self.style.SUCCESS(
                    "SUCCESS: Test email queued/sent."))
            else:
                self.stdout.write(self.style.WARNING(
                    "WARNING: send() returned 0 (not sent)."))
        except Exception as e:
            self.stderr.write(self.style.ERROR(
                f"ERROR: {e.__class__.__name__}: {e}"))
            raise CommandError("Failed to send test email")
