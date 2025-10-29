from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.throttling import UserRateThrottle, AnonRateThrottle
from .filters import AdvertisementFilter
from .models import Advertisement, AdvertisementStatusChoices
from .permissions import IsOwnerOrAdmin
from .serializers import AdvertisementSerializer


class AdvertisementViewSet(ModelViewSet):
    """ViewSet для объявлений."""

    # TODO: настройте ViewSet, укажите атрибуты для кверисета,
    #   сериализаторов и фильтров
    queryset = Advertisement.objects.all()
    serializer_class = AdvertisementSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = AdvertisementFilter
    throttle_classes = [UserRateThrottle, AnonRateThrottle]

    def get_permissions(self):
        """Получение прав для действий."""
        if self.action == 'create':
            return [IsAuthenticated()]
        elif self.action in ['update', 'partial_update', 'destroy']:
            return [IsOwnerOrAdmin()]
        return []

    def get_queryset(self):
        """Возвращает queryset в зависимости от пользователя."""
        queryset = super().get_queryset()
        if not self.request.user.is_authenticated:
            queryset = queryset.exclude(
                status=AdvertisementStatusChoices.DRAFT
            )
        else:
            queryset = queryset.exclude(
                status=AdvertisementStatusChoices.DRAFT,
            ).exclude(
                status=AdvertisementStatusChoices.DRAFT,
                creator__id=self.request.user.id
            )
        return queryset
