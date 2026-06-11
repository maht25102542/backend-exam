from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend

from apis.models import School
from apis.serializers import (
    SchoolSerializer,
    SchoolDetailSerializer
)
from apis.filters import SchoolFilter


class SchoolViewSet(ModelViewSet):
    queryset = School.objects.all()

    filter_backends = [DjangoFilterBackend]
    filterset_class = SchoolFilter

    def get_serializer_class(self):
        if self.action == "retrieve":
            return SchoolDetailSerializer

        return SchoolSerializer