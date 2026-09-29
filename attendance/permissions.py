from rest_framework.permissions import BasePermission

from organizations.models import Role


class AttendancePermission(BasePermission):
    message = "You do not have permission to manage attendance."

    allowed_roles = {
        Role.COMPANY_ADMIN,
        Role.COLLEGE_ADMIN,
        Role.HOD,
        Role.HEAD_ATTENDANCE_COORDINATOR,
        Role.ATTENDANCE_COORDINATOR,
        Role.TEACHER,
    }

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        return request.user.role_assignments.filter(
            is_active=True,
            role__in=self.allowed_roles,
        ).exists()

class AttendanceQueryPermission(BasePermission):
    reviewer_roles = {
        Role.COMPANY_ADMIN,
        Role.COLLEGE_ADMIN,
        Role.HOD,
        Role.HEAD_ATTENDANCE_COORDINATOR,
    }

    def _is_reviewer(self, user):
        return user.role_assignments.filter(
            is_active=True,
            role__in=self.reviewer_roles,
        ).exists()

    def _is_student(self, user):
        return (
            user.role_assignments.filter(
                is_active=True,
                role=Role.STUDENT,
            ).exists()
            and hasattr(user, "student_profile")
        )

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if view.action == "create":
            return self._is_student(request.user)

        if view.action in {
            "approve",
            "reject",
            "update",
            "partial_update",
            "destroy",
        }:
            return self._is_reviewer(request.user)

        return (
            self._is_student(request.user)
            or self._is_reviewer(request.user)
        )
