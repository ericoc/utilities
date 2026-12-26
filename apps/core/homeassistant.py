from datetime import datetime, time
from decimal import Decimal
from json import dumps, loads
from ssl import VERIFY_X509_STRICT, create_default_context

from certifi import where
from django.conf import settings
from django.contrib.humanize.templatetags.humanize import intcomma
from django.core.management.base import BaseCommand, CommandError
from django.utils.timezone import make_aware
from websockets.sync.client import connect


# External statistics use "source:name" ID.
STATISTIC_SOURCE = "utilities"

# Send statistics in batches to avoid Home Assistant size limits.
BATCH_SIZE = 5000


def get_statistics(model, date_field, value_field):
    """
    List usage, by date, as Home Assistant statistics.

    Usage is recorded at the hour given, or midnight (local time) of each date,
    where "sum" is the running total that Home Assistant derives usage from.
    """
    total = Decimal(0)
    statistics = []
    usages = model.objects.order_by(date_field)
    for start, value in usages.values_list(date_field, value_field):
        total += value
        if not isinstance(start, datetime):
            start = make_aware(datetime.combine(start, time.min))
        statistics.append({
            "start": start.isoformat(),
            "state": float(value),
            "sum": float(total),
        })
    return statistics


def import_statistics(url, token, metadata, statistics, ca_file=None):
    """Send statistics to the Home Assistant WebSocket API."""

    # http:// becomes ws://, and https:// becomes wss://.
    ws_url = f"{url.rstrip('/')}/api/websocket".replace("http", "ws", 1)

    # Trust certifi authorities, in addition to those of the system.
    ssl_context = None
    if ws_url.startswith("wss://"):
        ssl_context = create_default_context()
        ssl_context.load_verify_locations(cafile=where())

        # Trust any custom certificate authority.
        if ca_file:
            ssl_context.load_verify_locations(cafile=ca_file)
            ssl_context.verify_flags &= ~VERIFY_X509_STRICT

    with connect(ws_url, open_timeout=10, ssl=ssl_context) as websocket:

        def receive():
            return loads(websocket.recv(timeout=30))

        # Home Assistant authentication.
        receive()
        websocket.send(dumps({"type": "auth", "access_token": token}))
        auth = receive()
        if auth["type"] != "auth_ok":
            raise CommandError(
                f"Home Assistant login failed: {auth.get('message')}"
            )

        # Each message needs an ID greater than last.
        batches = range(0, len(statistics), BATCH_SIZE)
        for message_id, first in enumerate(batches, start=1):
            websocket.send(dumps({
                "id": message_id,
                "type": "recorder/import_statistics",
                "metadata": metadata,
                "stats": statistics[first:first + BATCH_SIZE],
            }))
            result = receive()
            if not result.get("success"):
                error = result.get("error", {}).get("message")
                raise CommandError(f"Home Assistant import failed: {error}")


class HomeAssistantCommand(BaseCommand):
    """
    Export usage data of utility from to Home Assistant.
    All usage is sent every time. Home Assistant updates any existing dates.
    """
    date_field = None
    model = None
    statistic_name = None
    unit = None
    unit_class = "volume"
    value_field = None

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Show statistics, without sending to Home Assistant."
        )

    def handle(self, *args, **options):
        statistics = get_statistics(
            model=self.model,
            date_field=self.date_field,
            value_field=self.value_field
        )
        if not statistics:
            raise CommandError(f"No {self.statistic_name} usage found.")

        if options["dry_run"]:
            for statistic in statistics:
                self.stdout.write(
                    f"{statistic['start']}\t{statistic['state']} {self.unit}"
                    f"\t(total {statistic['sum']})"
                )
            self.stdout.write(f"Total:\t{len(statistics)} (not sent)")
            return

        url = getattr(settings, "HOMEASSISTANT_URL", None)
        token = getattr(settings, "HOMEASSISTANT_TOKEN", None)
        if not url or not token:
            raise CommandError(
                "Set HOMEASSISTANT_URL and HOMEASSISTANT_TOKEN in settings.py!"
            )

        statistic_id = f"{STATISTIC_SOURCE}:{self.model._meta.db_table}"
        metadata = {
            "has_sum": True,
            "mean_type": 0,
            "name": self.statistic_name,
            "source": STATISTIC_SOURCE,
            "statistic_id": statistic_id,
            "unit_class": self.unit_class,
            "unit_of_measurement": self.unit,
        }

        try:
            import_statistics(
                url=url,
                token=token,
                metadata=metadata,
                statistics=statistics,
                ca_file=getattr(settings, "HOMEASSISTANT_CA_FILE", None)
            )
        except CommandError:
            raise
        except Exception as exc:
            raise CommandError(f"Home Assistant error: {exc!r}") from exc

        self.stdout.write(self.style.SUCCESS(
            f"Sent:\t{intcomma(len(statistics))}"
            f" {self.model._meta.verbose_name_plural}"
            f" to {statistic_id}"
        ))
        self.stdout.write(self.style.SUCCESS("Done."))
