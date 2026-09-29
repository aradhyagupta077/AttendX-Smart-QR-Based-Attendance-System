from rest_framework import serializers

from .models import StudentProfile, TeacherProfile


class StudentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentProfile
        fields = (
            "id",
            "user",
            "college",
            "department",
            "admission_number",
            "roll_number",
            "phone",
            "admission_date",
            "is_active",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )


class TeacherProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeacherProfile
        fields = (
            "id",
            "user",
            "college",
            "department",
            "employee_id",
            "designation",
            "phone",
            "is_active",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )
