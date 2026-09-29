from django.contrib import admin

from .models import StudentProfile, TeacherProfile


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "admission_number",
        "roll_number",
        "college",
        "department",
        "is_active",
    )
    list_filter = (
        "college",
        "department",
        "is_active",
    )
    search_fields = (
        "user__email",
        "admission_number",
        "roll_number",
    )


@admin.register(TeacherProfile)
class TeacherProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "employee_id",
        "designation",
        "college",
        "department",
        "is_active",
    )
    list_filter = (
        "college",
        "department",
        "is_active",
    )
    search_fields = (
        "user__email",
        "employee_id",
        "designation",
    )
