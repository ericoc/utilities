from rest_framework.routers import DefaultRouter

from apps.electric.api.viewsets import (
    APIElectricUsageViewSet, APIElectricUsageViewSetAll
)
from apps.natural_gas.api.viewsets import (
    APINaturalGasUsageViewSet, APINaturalGasUsageViewSetAll
)
from apps.water.api.viewsets import (
    APIWaterUsageViewSet, APIWaterUsageViewSetAll
)


api_router = DefaultRouter()
api_router.register(
    prefix=r"electric/all",
    viewset=APIElectricUsageViewSetAll,
    basename="electric-all"
)
api_router.register("electric", APIElectricUsageViewSet)

api_router.register(
    prefix=r"natural_gas/all",
    viewset=APINaturalGasUsageViewSetAll,
    basename="natural_gas-all"
)
api_router.register("natural_gas", APINaturalGasUsageViewSet)

api_router.register(
    prefix=r"water/all",
    viewset=APIWaterUsageViewSetAll,
    basename="water-all"
)
api_router.register("water", APIWaterUsageViewSet)
