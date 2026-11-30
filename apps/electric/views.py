from django.db.models import Avg, Count, Max, Min
from django.db.models.functions import ExtractHour

from apps.core.views.utility import UtilityView

from .models import ElectricUsage


class ElectricView(UtilityView):
    """Electric usage view."""


class ElectricHoursView(UtilityView):
    """Electric usage average per hour."""
    template_name = "electric_hours.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Average kWh by hour of day.
        per_hour = {
            row["hour_of_day"]: row
            for row in ElectricUsage.objects.annotate(
                hour_of_day=ExtractHour("hour")
            ).values("hour_of_day").annotate(
                average=Avg("kwh"),
                count=Count("hour")
            ).order_by("hour_of_day")
        }

        context["hours"] = []
        for hour in range(24):
            context["hours"].append({
                "hour": hour,
                "average": float(per_hour.get(hour, {}).get("average") or 0),
                "count": per_hour.get(hour, {}).get("count", 0),
            })

        context["span"] = ElectricUsage.objects.aggregate(
            first=Min("hour"),
            last=Max("hour"),
            count=Count("hour")
        )

        return context
