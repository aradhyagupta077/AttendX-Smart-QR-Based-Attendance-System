from django.core.exceptions import ValidationError
from django.db import models


class TimetableEntry(models.Model):
    class DayOfWeek(models.IntegerChoices):
        MONDAY = 0, "Monday"
        TUESDAY = 1, "Tuesday"
        WEDNESDAY = 2, "Wednesday"
        THURSDAY = 3, "Thursday"
        FRIDAY = 4, "Friday"
        SATURDAY = 5, "Saturday"

    academic_session = models.ForeignKey(
        "academics.AcademicSession",
        on_delete=models.CASCADE,
        related_name="timetable_entries",
    )
    class_section = models.ForeignKey(
        "academics.ClassSection",
        on_delete=models.CASCADE,
        related_name="timetable_entries",
    )
    subject = models.ForeignKey(
        "academics.Subject",
        on_delete=models.CASCADE,
        related_name="timetable_entries",
    )
    teacher = models.ForeignKey(
        "admissions.TeacherProfile",
        on_delete=models.CASCADE,
        related_name="timetable_entries",
    )
    room = models.ForeignKey(
        "academics.Room",
        on_delete=models.CASCADE,
        related_name="timetable_entries",
    )
    day_of_week = models.PositiveSmallIntegerField(
        choices=DayOfWeek.choices,
    )
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.start_time >= self.end_time:
            raise ValidationError(
                "End time must be later than start time."
            )

        overlapping_entries = TimetableEntry.objects.filter(
            academic_session=self.academic_session,
            day_of_week=self.day_of_week,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time,
        ).exclude(pk=self.pk)

        if overlapping_entries.filter(room=self.room).exists():
            raise ValidationError(
                "This room is already occupied during this time."
            )

        if overlapping_entries.filter(teacher=self.teacher).exists():
            raise ValidationError(
                "This teacher is already assigned during this time."
            )

        if overlapping_entries.filter(
            class_section=self.class_section
        ).exists():
            raise ValidationError(
                "This class already has another subject during this time."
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

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"{self.class_section} - "
            f"{self.subject} - "
            f"{self.get_day_of_week_display()}"
        )
