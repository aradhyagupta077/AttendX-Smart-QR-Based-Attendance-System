from django.urls import path

from .views import AttendanceExcelExportView


urlpatterns = [
    path(
        "attendance/excel/",
        AttendanceExcelExportView.as_view(),
        name="attendance-excel-export",
    ),
]
