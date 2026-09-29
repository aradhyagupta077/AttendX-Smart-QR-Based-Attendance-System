from django.contrib import admin

from .models import Company, College, Department, RoleAssignment


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "is_active",
        "created_at",
    )
    search_fields = (
        "name",
        "code",
    )
    list_filter = (
        "is_active",
    )


@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "company",
        "is_active",
        "created_at",
    )
    search_fields = (
        "name",
        "code",
    )
    list_filter = (
        "company",
        "is_active",
    )


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "college",
        "is_active",
        "created_at",
    )
    search_fields = (
        "name",
        "code",
    )
    list_filter = (
        "college",
        "is_active",
    )

@admin.register(RoleAssignment)
class RoleAssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "role",
        "company",
        "college",
        "department",
        "is_active",
        "created_at",
    )

    list_filter = (
        "role",
        "is_active",
        "company",
        "college",
        "department",
    )

    search_fields = (
        "user__email",
    )
