from apps.core.homeassistant import HomeAssistantCommand

from ...models import ElectricUsage


class Command(HomeAssistantCommand):
    """Export electric usage data to Home Assistant."""
    date_field = "hour"
    help = "Send electric usage data to Home Assistant."
    model = ElectricUsage
    statistic_name = "Electric"
    unit = "kWh"
    unit_class = "energy"
    value_field = "kwh"
