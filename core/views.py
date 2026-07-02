from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.permissions import (
    AllowAny,
    IsAuthenticated,
    IsAuthenticatedOrReadOnly,
)

from core import filters, models, serializers


class BaseViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend]


class TeamGroupViewSet(BaseViewSet):
    queryset = models.TeamGroup.objects.all()
    serializer_class = serializers.TeamGroupSerializer
    filterset_class = filters.TeamGroupFilter


class TeamViewSet(BaseViewSet):
    queryset = models.Team.objects.all()
    serializer_class = serializers.TeamSerializer


class PlayerViewSet(BaseViewSet):
    queryset = models.Player.objects.all()
    serializer_class = serializers.PlayerSerializer


class CoachViewSet(BaseViewSet):
    queryset = models.Coach.objects.all()
    serializer_class = serializers.CoachSerializer
