from django.conf import settings
from django.db import models


class StudentProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="student_profile",
    )
    college = models.ForeignKey(
        "organizations.College",
        on_delete=models.CASCADE,
        related_name="student_profiles",
    )
    department = models.ForeignKey(
        "organizations.Department",
        on_delete=models.CASCADE,
        related_name="student_profiles",
    )
    admission_number = models.CharField(
        max_length=50,
        unique=True,
    )
    roll_number = models.CharField(max_length=50)
    phone = models.CharField(max_length=20, blank=True)
    admission_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.admission_number}"


class TeacherProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="teacher_profile",
    )
    college = models.ForeignKey(
        "organizations.College",
        on_delete=models.CASCADE,
        related_name="teacher_profiles",
    )
    department = models.ForeignKey(
        "organizations.Department",
        on_delete=models.CASCADE,
        related_name="teacher_profiles",
    )
    employee_id = models.CharField(
        max_length=50,
        unique=True,
    )
    designation = models.CharField(
        max_length=100,
        blank=True,
    )
    phone = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.employee_id}"
