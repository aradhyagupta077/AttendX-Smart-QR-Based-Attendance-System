from django.contrib import admin

from .models import TimetableEntry


@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = (
        "class_section",
        "subject",
        "teacher",
        "room",
        "academic_session",
        "day_of_week",
        "start_time",
        "end_time",
        "is_active",
    )

    list_filter = (
        "academic_session",
        "class_section",
        "subject",
        "teacher",
        "room",
        "day_of_week",
        "is_active",
    )

    search_fields = (
        "class_section__name",
        "subject__name",
        "subject__code",
        "teacher__user__email",
        "room__code",
    )
