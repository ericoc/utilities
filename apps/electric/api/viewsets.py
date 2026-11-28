from apps.core.api.viewsets import APIUtilityViewSet

from .serializers import ElectricUsageSerializer

from ..models import ElectricUsage


class APIElectricUsageViewSet(APIUtilityViewSet):
    """Django-Rest-Framework (DRF) electric usage API view-set."""
    model = ElectricUsage
    queryset = model.objects.all()
    serializer_class = ElectricUsageSerializer


class APIElectricUsageViewSetAll(APIElectricUsageViewSet):
    """Django-Rest-Framework (DRF) electric usage API view-set of all hours."""
    pagination_class = None
