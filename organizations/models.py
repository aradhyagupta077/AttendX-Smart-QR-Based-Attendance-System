from django.db import models
from django.conf import settings

class Company(models.Model):
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50, unique=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class College(models.Model):
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="colleges",
    )
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50)
    address = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["company", "code"],
                name="unique_college_code_per_company",
            )
        ]

    def __str__(self):
        return self.name


class Department(models.Model):
    college = models.ForeignKey(
        College,
        on_delete=models.CASCADE,
        related_name="departments",
    )
    name = models.CharField(max_length=150)
    code = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["college", "code"],
                name="unique_department_code_per_college",
            )
        ]

    def __str__(self):
        return self.name

class Role(models.TextChoices):
    COMPANY_ADMIN = "COMPANY_ADMIN", "Company Admin"
    COLLEGE_ADMIN = "COLLEGE_ADMIN", "College Admin"
    HOD = "HOD", "HOD"
    HEAD_ATTENDANCE_COORDINATOR = (
        "HEAD_ATTENDANCE_COORDINATOR",
        "Head Attendance Coordinator",
    )
    ATTENDANCE_COORDINATOR = (
        "ATTENDANCE_COORDINATOR",
        "Attendance Coordinator",
    )
    TEACHER = "TEACHER", "Teacher"
    STUDENT = "STUDENT", "Student"


class RoleAssignment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="role_assignments",
    )
    role = models.CharField(
        max_length=40,
        choices=Role.choices,
    )
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="role_assignments",
        null=True,
        blank=True,
    )
    college = models.ForeignKey(
        College,
        on_delete=models.CASCADE,
        related_name="role_assignments",
        null=True,
        blank=True,
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name="role_assignments",
        null=True,
        blank=True,
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.get_role_display()}"
