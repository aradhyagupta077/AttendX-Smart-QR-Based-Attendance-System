from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import College, Company, Department, Role


class OrganizationScopedPermission(BasePermission):
    message = "You do not have permission to access this organization data."

    def _assignments(self, user):
        return user.role_assignments.filter(is_active=True)

    def _can_view(self, user, obj):
        assignments = self._assignments(user)

        if isinstance(obj, Company):
            return assignments.filter(
                role=Role.COMPANY_ADMIN,
                company_id=obj.id,
            ).exists()

        if isinstance(obj, College):
            return (
                assignments.filter(
                    role=Role.COMPANY_ADMIN,
                    company_id=obj.company_id,
                ).exists()
                or assignments.filter(
                    role=Role.COLLEGE_ADMIN,
                    college_id=obj.id,
                ).exists()
                or assignments.filter(
                    role=Role.HOD,
                    department__college_id=obj.id,
                ).exists()
            )

        if isinstance(obj, Department):
            return (
                assignments.filter(
                    role=Role.COMPANY_ADMIN,
                    company_id=obj.college.company_id,
                ).exists()
                or assignments.filter(
                    role=Role.COLLEGE_ADMIN,
                    college_id=obj.college_id,
                ).exists()
                or assignments.filter(
                    role=Role.HOD,
                    department_id=obj.id,
                ).exists()
            )

        return False

    def _can_edit(self, user, obj):
        assignments = self._assignments(user)

        if isinstance(obj, Company):
            return assignments.filter(
                role=Role.COMPANY_ADMIN,
                company_id=obj.id,
            ).exists()

        if isinstance(obj, College):
            return (
                assignments.filter(
                    role=Role.COMPANY_ADMIN,
                    company_id=obj.company_id,
                ).exists()
                or assignments.filter(
                    role=Role.COLLEGE_ADMIN,
                    college_id=obj.id,
                ).exists()
            )

        if isinstance(obj, Department):
            return (
                assignments.filter(
                    role=Role.COMPANY_ADMIN,
                    company_id=obj.college.company_id,
                ).exists()
                or assignments.filter(
                    role=Role.COLLEGE_ADMIN,
                    college_id=obj.college_id,
                ).exists()
                or assignments.filter(
                    role=Role.HOD,
                    department_id=obj.id,
                ).exists()
            )

        return False

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        assignments = self._assignments(request.user)

        if not assignments.exists():
            return False

        # For now, only Company Admin can create new organization records.
        if getattr(view, "action", None) == "create":
            return assignments.filter(
                role=Role.COMPANY_ADMIN
            ).exists()

        return True

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return self._can_view(request.user, obj)

        return self._can_edit(request.user, obj)
