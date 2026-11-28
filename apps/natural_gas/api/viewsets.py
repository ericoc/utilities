from apps.core.api.viewsets import APIUtilityViewSet

from .serializers import NaturalGasUsageSerializer

from ..models import NaturalGasUsage


class APINaturalGasUsageViewSet(APIUtilityViewSet):
    """Django-Rest-Framework (DRF) natural gas usage API view-set."""
    model = NaturalGasUsage
    queryset = model.objects.all()
    serializer_class = NaturalGasUsageSerializer


class APINaturalGasUsageViewSetAll(APINaturalGasUsageViewSet):
    """Django-Rest-Framework (DRF) natural gas usage API view-set of all months."""
    pagination_class = None
