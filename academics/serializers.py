from rest_framework import serializers

from .models import StudentEnrollment, TeacherSubjectAssignment


class StudentEnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentEnrollment
        fields = (
            "id",
            "student",
            "class_section",
            "academic_session",
            "is_active",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )


class TeacherSubjectAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeacherSubjectAssignment
        fields = (
            "id",
            "teacher",
            "subject",
            "class_section",
            "academic_session",
            "is_active",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )
