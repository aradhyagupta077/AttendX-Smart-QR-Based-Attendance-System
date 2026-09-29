from rest_framework import serializers

from .models import (
    AttendanceRecord,
    AttendanceSession,
    AttendanceSessionBench,
    AttendanceQuery,
    AttendanceQRCode,
)


class AttendanceSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceSession
        fields = (
            "id",
            "academic_session",
            "class_section",
            "subject",
            "teacher",
            "room",
            "session_date",
            "start_time",
            "end_time",
            "status",
            "created_by",
            "opened_at",
            "closed_at",
        )
        read_only_fields = (
            "id",
            "created_by",
            "opened_at",
            "closed_at",
        )


class AttendanceRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceRecord
        fields = (
            "id",
            "attendance_session",
            "student",
            "status",
            "source",
            "marked_by",
            "marked_at",
        )
        read_only_fields = (
            "id",
            "marked_by",
            "marked_at",
        )


class AttendanceSessionBenchSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceSessionBench
        fields = (
            "id",
            "attendance_session",
            "bench",
            "is_locked",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )

class AttendanceQuerySerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceQuery
        fields = (
            "id",
            "student",
            "requested_from",
            "requested_to",
            "subject",
            "reason",
            "application_file",
            "status",
            "reviewed_by",
            "reviewer_remarks",
            "reviewed_at",
            "created_at",
        )
        read_only_fields = (
            "id",
            "student",
            "status",
            "reviewed_by",
            "reviewer_remarks",
            "reviewed_at",
            "created_at",
        )
