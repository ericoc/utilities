from apps.core.homeassistant import HomeAssistantCommand

from ...models import NaturalGasUsage


class Command(HomeAssistantCommand):
    """Export natural gas usage data to Home Assistant."""
    date_field = "month"
    help = "Send natural gas usage data to Home Assistant."
    model = NaturalGasUsage
    statistic_name = "Natural Gas"
    unit = "CCF"
    value_field = "ccf"
