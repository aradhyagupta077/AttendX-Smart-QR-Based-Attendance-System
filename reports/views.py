from datetime import date
from io import BytesIO
from django.utils import timezone
from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema
from attendance.models import AttendanceRecord


class AttendanceExcelExportView(APIView):
    permission_classes = [IsAuthenticated]
    @extend_schema(
    responses=OpenApiTypes.BINARY
)
    def get(self, request):
        user = request.user

        has_role = user.role_assignments.filter(
            is_active=True
        ).exists()

        if not has_role:
            return HttpResponse(
                "You do not have permission to export attendance.",
                status=403,
            )

        date_from_text = request.query_params.get("date_from")
        date_to_text = request.query_params.get("date_to")

        try:
            date_from = (
                date.fromisoformat(date_from_text)
                if date_from_text
                else date.min
            )
            date_to = (
                date.fromisoformat(date_to_text)
                if date_to_text
                else date.max
            )
        except ValueError:
            return HttpResponse(
                "Dates must use YYYY-MM-DD format.",
                status=400,
            )

        if date_from > date_to:
            return HttpResponse(
                "date_from cannot be later than date_to.",
                status=400,
            )

        records = AttendanceRecord.objects.select_related(
            "student__user",
            "attendance_session__class_section",
            "attendance_session__subject",
            "attendance_session__teacher__user",
        ).filter(
            attendance_session__session_date__range=(
                date_from,
                date_to,
            )
        )

        if hasattr(user, "student_profile"):
            records = records.filter(
                student=user.student_profile
            )

        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = "Attendance"

        headers = [
            "Student Email",
            "Admission Number",
            "Class",
            "Subject",
            "Date",
            "Status",
            "Source",
            "Marked At",
            "Teacher",
        ]

        worksheet.append(headers)

        for cell in worksheet[1]:
            cell.font = Font(bold=True)

        for record in records:
            worksheet.append([
                record.student.user.email,
                record.student.admission_number,
                record.attendance_session.class_section.name,
                record.attendance_session.subject.name,
                record.attendance_session.session_date,
                record.status,
                record.source,
                timezone.localtime(record.marked_at).replace(tzinfo=None),
                record.attendance_session.teacher.user.email,
            ])

        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        for column in worksheet.columns:
            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:
                value = str(cell.value) if cell.value else ""
                max_length = max(max_length, len(value))

            worksheet.column_dimensions[column_letter].width = (
                min(max_length + 2, 40)
            )

        output = BytesIO()
        workbook.save(output)
        output.seek(0)

        response = HttpResponse(
            output.getvalue(),
            content_type=(
                "application/vnd.openxmlformats-officedocument."
                "spreadsheetml.sheet"
            ),
        )
        response["Content-Disposition"] = (
            'attachment; filename="attendance_report.xlsx"'
        )

        return response
