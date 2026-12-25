from apps.core.homeassistant import HomeAssistantCommand

from ...models import WaterUsage


class Command(HomeAssistantCommand):
    """Export water usage data to Home Assistant."""
    date_field = "day"
    help = "Send water usage data to Home Assistant."
    model = WaterUsage
    statistic_name = "Water"
    unit = "gal"
    value_field = "gallons"
