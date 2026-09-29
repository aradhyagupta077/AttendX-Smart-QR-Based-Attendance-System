from rest_framework.viewsets import ModelViewSet

from organizations.permissions import OrganizationScopedPermission

from .models import StudentProfile, TeacherProfile
from .serializers import (
    StudentProfileSerializer,
    TeacherProfileSerializer,
)


class StudentProfileViewSet(ModelViewSet):
    queryset = StudentProfile.objects.all()
    serializer_class = StudentProfileSerializer
    permission_classes = [OrganizationScopedPermission]


class TeacherProfileViewSet(ModelViewSet):
    queryset = TeacherProfile.objects.all()
    serializer_class = TeacherProfileSerializer
    permission_classes = [OrganizationScopedPermission]
