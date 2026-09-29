from rest_framework import serializers

from .models import Company, College, Department


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = (
            "id",
            "name",
            "code",
            "is_active",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )


class CollegeSerializer(serializers.ModelSerializer):
    class Meta:
        model = College
        fields = (
            "id",
            "company",
            "name",
            "code",
            "address",
            "email",
            "is_active",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = (
            "id",
            "college",
            "name",
            "code",
            "is_active",
            "created_at",
        )
        read_only_fields = (
            "id",
            "created_at",
        )
