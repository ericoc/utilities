from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    """
    Export usage data of each utility to Home Assistant.
    """
    help = "Send electric, natural gas, and water usage data to Home Assistant."

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Show statistics, without sending to Home Assistant."
        )

    def handle(self, *args, **options):
        for utility in ("electric", "natural_gas", "water"):
            call_command(
                f"{utility}_homeassistant",
                dry_run=options["dry_run"],
                stdout=self.stdout,
                stderr=self.stderr
            )
