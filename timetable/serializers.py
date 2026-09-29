from rest_framework import serializers

from .models import TimetableEntry


class TimetableEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = TimetableEntry
        fields = (
            "id",
            "academic_session",
            "class_section",
            "subject",
            "teacher",
            "room",
            "day_of_week",
            "start_time",
            "end_time",
            "is_active",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )
