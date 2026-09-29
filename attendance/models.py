import uuid
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class AttendanceSession(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        CLOSED = "CLOSED", "Closed"
        CANCELLED = "CANCELLED", "Cancelled"

    academic_session = models.ForeignKey(
        "academics.AcademicSession",
        on_delete=models.CASCADE,
        related_name="attendance_sessions",
    )
    class_section = models.ForeignKey(
        "academics.ClassSection",
        on_delete=models.CASCADE,
        related_name="attendance_sessions",
    )
    subject = models.ForeignKey(
        "academics.Subject",
        on_delete=models.CASCADE,
        related_name="attendance_sessions",
    )
    teacher = models.ForeignKey(
        "admissions.TeacherProfile",
        on_delete=models.CASCADE,
        related_name="attendance_sessions",
    )
    room = models.ForeignKey(
        "academics.Room",
        on_delete=models.CASCADE,
        related_name="attendance_sessions",
    )
    session_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_attendance_sessions",
    )
    opened_at = models.DateTimeField(auto_now_add=True)
    closed_at = models.DateTimeField(null=True, blank=True)

    def clean(self):
        if self.start_time >= self.end_time:
            raise ValidationError(
                "End time must be later than start time."
            )

        valid_assignment = (
            self.teacher.subject_assignments.filter(
                subject=self.subject,
                class_section=self.class_section,
                academic_session=self.academic_session,
                is_active=True,
            ).exists()
        )

        if not valid_assignment:
            raise ValidationError(
                "This teacher is not assigned to this subject and class."
            )

        if (
            self.class_section.academic_session_id
            != self.academic_session_id
        ):
            raise ValidationError(
                "The class and attendance session must use the same "
                "academic session."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"{self.class_section} - "
            f"{self.subject} - "
            f"{self.session_date}"
        )


class AttendanceRecord(models.Model):
    class Status(models.TextChoices):
        PRESENT = "PRESENT", "Present"
        ABSENT = "ABSENT", "Absent"
        LATE = "LATE", "Late"
        EXCUSED = "EXCUSED", "Excused"

    class Source(models.TextChoices):
        MANUAL = "MANUAL", "Manual"
        QR = "QR", "QR Code"

    attendance_session = models.ForeignKey(
        AttendanceSession,
        on_delete=models.CASCADE,
        related_name="attendance_records",
    )
    student = models.ForeignKey(
        "admissions.StudentProfile",
        on_delete=models.CASCADE,
        related_name="attendance_records",
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ABSENT,
    )
    source = models.CharField(
        max_length=10,
        choices=Source.choices,
        default=Source.MANUAL,
    )
    marked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="marked_attendance_records",
    )
    marked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["attendance_session", "student"],
                name="unique_student_attendance_per_session",
            )
        ]

    def clean(self):
        is_enrolled = (
            self.student.enrollments.filter(
                class_section=self.attendance_session.class_section,
                academic_session=(
                    self.attendance_session.academic_session
                ),
                is_active=True,
            ).exists()
        )

        if not is_enrolled:
            raise ValidationError(
                "This student is not enrolled in the attendance class."
            )

        if self.attendance_session.status != (
            AttendanceSession.Status.ACTIVE
        ):
            raise ValidationError(
                "Attendance cannot be marked in a closed or cancelled session."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.status}"

class AttendanceQRCode(models.Model):
    attendance_session = models.OneToOneField(
        AttendanceSession,
        on_delete=models.CASCADE,
        related_name="qr_code",
    )
    token = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
    )
    expires_at = models.DateTimeField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_valid(self):
        from django.utils import timezone

        return (
            self.is_active
            and timezone.now() < self.expires_at
            and self.attendance_session.status
            == AttendanceSession.Status.ACTIVE
        )

    def __str__(self):
        return f"QR - {self.attendance_session}"

class AttendanceSessionBench(models.Model):
    attendance_session = models.ForeignKey(
        AttendanceSession,
        on_delete=models.CASCADE,
        related_name="session_benches",
    )
    bench = models.ForeignKey(
        "classrooms.Bench",
        on_delete=models.CASCADE,
        related_name="attendance_sessions",
    )
    is_locked = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["attendance_session", "bench"],
                name="unique_bench_per_attendance_session",
            )
        ]

    def __str__(self):
        status = "Locked" if self.is_locked else "Unlocked"
        return (
            f"{self.attendance_session} - "
            f"{self.bench.label} - {status}"
        )

class AttendanceQuery(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"

    student = models.ForeignKey(
        "admissions.StudentProfile",
        on_delete=models.CASCADE,
        related_name="attendance_queries",
    )
    requested_from = models.DateField()
    requested_to = models.DateField()
    subject = models.ForeignKey(
        "academics.Subject",
        on_delete=models.SET_NULL,
        related_name="attendance_queries",
        null=True,
        blank=True,
    )
    reason = models.TextField()
    application_file = models.FileField(
        upload_to="attendance-applications/",
        null=True,
        blank=True,
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="reviewed_attendance_queries",
        null=True,
        blank=True,
    )
    reviewer_remarks = models.TextField(blank=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.requested_from > self.requested_to:
            raise ValidationError(
                "The starting date cannot be after the ending date."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"{self.student} - "
            f"{self.requested_from} to {self.requested_to}"
        )
