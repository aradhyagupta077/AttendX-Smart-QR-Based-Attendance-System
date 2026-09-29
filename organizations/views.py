from django.db.models import Q
from rest_framework.viewsets import ModelViewSet

from .models import College, Company, Department, Role
from .permissions import OrganizationScopedPermission
from .serializers import (
    CollegeSerializer,
    CompanySerializer,
    DepartmentSerializer,
)


class CompanyViewSet(ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [OrganizationScopedPermission]

    def get_queryset(self):
        return Company.objects.filter(
            role_assignments__user=self.request.user,
            role_assignments__role=Role.COMPANY_ADMIN,
            role_assignments__is_active=True,
        ).distinct()


class CollegeViewSet(ModelViewSet):
    queryset = College.objects.all()
    serializer_class = CollegeSerializer
    permission_classes = [OrganizationScopedPermission]

    def get_queryset(self):
        assignments = self.request.user.role_assignments.filter(
            is_active=True
        )

        company_ids = assignments.filter(
            role=Role.COMPANY_ADMIN,
            company__isnull=False,
        ).values_list("company_id", flat=True)

        college_ids = assignments.filter(
            role=Role.COLLEGE_ADMIN,
            college__isnull=False,
        ).values_list("college_id", flat=True)

        department_ids = assignments.filter(
            role=Role.HOD,
            department__isnull=False,
        ).values_list("department_id", flat=True)

        return College.objects.filter(
            Q(company_id__in=company_ids)
            | Q(id__in=college_ids)
            | Q(departments__id__in=department_ids)
        ).distinct()


class DepartmentViewSet(ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [OrganizationScopedPermission]

    def get_queryset(self):
        assignments = self.request.user.role_assignments.filter(
            is_active=True
        )

        company_ids = assignments.filter(
            role=Role.COMPANY_ADMIN,
            company__isnull=False,
        ).values_list("company_id", flat=True)

        college_ids = assignments.filter(
            role=Role.COLLEGE_ADMIN,
            college__isnull=False,
        ).values_list("college_id", flat=True)

        department_ids = assignments.filter(
            role=Role.HOD,
            department__isnull=False,
        ).values_list("department_id", flat=True)

        return Department.objects.filter(
            Q(college__company_id__in=company_ids)
            | Q(college_id__in=college_ids)
            | Q(id__in=department_ids)
        ).distinct()
