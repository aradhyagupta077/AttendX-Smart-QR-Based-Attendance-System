from django.contrib import admin

from .models import Bench, ClassroomLayout


class BenchInline(admin.TabularInline):
    model = Bench
    extra = 0


@admin.register(ClassroomLayout)
class ClassroomLayoutAdmin(admin.ModelAdmin):
    list_display = (
        "room",
        "rows",
        "columns",
        "total_benches",
        "created_at",
    )
    inlines = [BenchInline]


@admin.register(Bench)
class BenchAdmin(admin.ModelAdmin):
    list_display = (
        "label",
        "classroom_layout",
        "row_number",
        "column_number",
        "is_active",
    )
    list_filter = (
        "classroom_layout",
        "is_active",
    )
    search_fields = (
        "label",
        "classroom_layout__room__code",
    )
