from rest_framework.viewsets import ModelViewSet

from organizations.permissions import OrganizationScopedPermission

from .models import StudentEnrollment, TeacherSubjectAssignment
from .serializers import (
    StudentEnrollmentSerializer,
    TeacherSubjectAssignmentSerializer,
)


class StudentEnrollmentViewSet(ModelViewSet):
    queryset = StudentEnrollment.objects.all()
    serializer_class = StudentEnrollmentSerializer
    permission_classes = [OrganizationScopedPermission]


class TeacherSubjectAssignmentViewSet(ModelViewSet):
    queryset = TeacherSubjectAssignment.objects.all()
    serializer_class = TeacherSubjectAssignmentSerializer
    permission_classes = [OrganizationScopedPermission]
