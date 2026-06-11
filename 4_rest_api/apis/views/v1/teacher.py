from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend

from apis.models import Teacher
from apis.serializers import (
                                TeacherSerializer,
                                TeacherDetailSerializer
                            )
from apis.filters import TeacherFilter


class TeacherViewSet(ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

    filter_backends = [DjangoFilterBackend]
    filterset_class = TeacherFilter

def get_serializer_class(self):
    if self.action == "retrieve":
        return TeacherDetailSerializer

    return TeacherSerializer