from django.contrib import admin

from .models import (
    AttendanceQRCode,
    AttendanceQuery,
    AttendanceRecord,
    AttendanceSession,
    AttendanceSessionBench,
)

@admin.register(AttendanceSession)
class AttendanceSessionAdmin(admin.ModelAdmin):
    list_display = (
        "class_section",
        "subject",
        "teacher",
        "room",
        "session_date",
        "start_time",
        "end_time",
        "status",
        "created_by",
    )

    list_filter = (
        "academic_session",
        "class_section",
        "subject",
        "teacher",
        "room",
        "session_date",
        "status",
    )

    search_fields = (
        "class_section__name",
        "subject__name",
        "subject__code",
        "teacher__user__email",
        "room__code",
    )


@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = (
        "attendance_session",
        "student",
        "status",
        "source",
        "marked_by",
        "marked_at",
    )

    list_filter = (
        "status",
        "source",
        "attendance_session",
    )

    search_fields = (
        "student__user__email",
        "student__admission_number",
    )

@admin.register(AttendanceQRCode)
class AttendanceQRCodeAdmin(admin.ModelAdmin):
    list_display = (
        "attendance_session",
        "token",
        "expires_at",
        "is_active",
        "created_at",
    )
    list_filter = (
        "is_active",
        "expires_at",
    )
    search_fields = (
        "attendance_session__class_section__name",
        "attendance_session__subject__name",
    )
    readonly_fields = (
        "token",
        "created_at",
    )

@admin.register(AttendanceSessionBench)
class AttendanceSessionBenchAdmin(admin.ModelAdmin):
    list_display = (
        "attendance_session",
        "bench",
        "is_locked",
        "created_at",
    )
    list_filter = (
        "attendance_session",
        "is_locked",
    )
    search_fields = (
        "bench__label",
        "attendance_session__class_section__name",
    )

@admin.register(AttendanceQuery)
class AttendanceQueryAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "requested_from",
        "requested_to",
        "subject",
        "status",
        "reviewed_by",
        "created_at",
    )

    list_filter = (
        "status",
        "subject",
        "requested_from",
        "requested_to",
    )

    search_fields = (
        "student__user__email",
        "student__admission_number",
        "reason",
    )

    readonly_fields = (
        "created_at",
        "reviewed_at",
    )
