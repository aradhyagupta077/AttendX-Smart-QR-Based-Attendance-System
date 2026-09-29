from django.contrib import admin

from .models import (
    AcademicSession,
    ClassSection,
    Course,
    Room,
    StudentEnrollment,
    Subject,
    TeacherSubjectAssignment,
)

@admin.register(AcademicSession)
class AcademicSessionAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "college",
        "start_date",
        "end_date",
        "is_active",
    )
    list_filter = (
        "college",
        "is_active",
    )
    search_fields = (
        "name",
        "college__name",
    )


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "department",
        "duration_years",
        "is_active",
    )
    list_filter = (
        "department",
        "is_active",
    )
    search_fields = (
        "name",
        "code",
    )


@admin.register(ClassSection)
class ClassSectionAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "course",
        "academic_session",
        "year_number",
        "semester_number",
        "is_active",
    )
    list_filter = (
        "course",
        "academic_session",
        "year_number",
        "semester_number",
        "is_active",
    )
    search_fields = (
        "name",
        "course__name",
        "course__code",
    )


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "college",
        "capacity",
        "is_active",
    )
    list_filter = (
        "college",
        "is_active",
    )
    search_fields = (
        "name",
        "code",
    )

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "code",
        "department",
        "course",
        "credits",
        "semester_number",
        "is_active",
    )
    list_filter = (
        "department",
        "course",
        "semester_number",
        "is_active",
    )
    search_fields = (
        "name",
        "code",
    )

@admin.register(StudentEnrollment)
class StudentEnrollmentAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "class_section",
        "academic_session",
        "is_active",
        "created_at",
    )
    list_filter = (
        "class_section",
        "academic_session",
        "is_active",
    )
    search_fields = (
        "student__user__email",
        "student__admission_number",
        "class_section__name",
    )


@admin.register(TeacherSubjectAssignment)
class TeacherSubjectAssignmentAdmin(admin.ModelAdmin):
    list_display = (
        "teacher",
        "subject",
        "class_section",
        "academic_session",
        "is_active",
        "created_at",
    )
    list_filter = (
        "subject",
        "class_section",
        "academic_session",
        "is_active",
    )
    search_fields = (
        "teacher__user__email",
        "teacher__employee_id",
        "subject__name",
        "subject__code",
    )
