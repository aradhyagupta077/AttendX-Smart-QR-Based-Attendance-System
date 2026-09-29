from datetime import timedelta
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from django.utils import timezone
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import extend_schema
from .models import (
    AttendanceQRCode,
    AttendanceRecord,
    AttendanceSession,
    AttendanceSessionBench,
    AttendanceQuery,
)

from .permissions import (
    AttendancePermission,
    AttendanceQueryPermission,
)
from .serializers import (
    AttendanceRecordSerializer,
    AttendanceSessionBenchSerializer,
    AttendanceSessionSerializer,
    AttendanceQuerySerializer,
)


class AttendanceSessionViewSet(ModelViewSet):
    queryset = AttendanceSession.objects.all()
    serializer_class = AttendanceSessionSerializer
    permission_classes = [AttendancePermission]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=["post"], url_path="close")
    def close(self, request, pk=None):
        session = self.get_object()

        if session.status != AttendanceSession.Status.ACTIVE:
            return Response(
                {
                    "detail": (
                        "Only an active session can be closed."
                    )
                },
                status=400,
            )

        session.status = AttendanceSession.Status.CLOSED
        session.closed_at = timezone.now()
        session.save()

        return Response(
            {
                "detail": (
                    "Attendance session closed successfully."
                )
            }
        )

    @action(
        detail=True,
        methods=["post"],
        url_path="generate-qr",
    )
    def generate_qr(self, request, pk=None):
        session = self.get_object()

        if session.status != AttendanceSession.Status.ACTIVE:
            return Response(
                {
                    "detail": (
                        "QR can only be generated for an active "
                        "attendance session."
                    )
                },
                status=400,
            )

        expires_at = timezone.now() + timedelta(minutes=5)

        qr_code, created = AttendanceQRCode.objects.get_or_create(
            attendance_session=session,
            defaults={
                "expires_at": expires_at,
                "is_active": True,
            },
        )

        if not created:
            qr_code.token = __import__("uuid").uuid4()
            qr_code.expires_at = expires_at
            qr_code.is_active = True
            qr_code.save()

        return Response(
            {
                "session_id": session.id,
                "token": str(qr_code.token),
                "expires_at": qr_code.expires_at,
                "message": (
                    "QR generated successfully. It expires in 5 minutes."
                ),
            }
        )


class AttendanceRecordViewSet(ModelViewSet):
    queryset = AttendanceRecord.objects.all()
    serializer_class = AttendanceRecordSerializer
    permission_classes = [AttendancePermission]

    def perform_create(self, serializer):
        serializer.save(marked_by=self.request.user)


class ScanQRCodeView(APIView):
    permission_classes = [IsAuthenticated]
    @extend_schema(
    request=OpenApiTypes.OBJECT,
    responses=OpenApiTypes.OBJECT,
    )

    def post(self, request):
        token = request.data.get("token")

        if not token:
            return Response(
                {"detail": "QR token is required."},
                status=400,
            )

        try:
            qr_code = AttendanceQRCode.objects.select_related(
                "attendance_session"
            ).get(token=token)
        except AttendanceQRCode.DoesNotExist:
            return Response(
                {"detail": "Invalid QR token."},
                status=400,
            )

        if not qr_code.is_valid:
            return Response(
                {"detail": "QR token is expired or inactive."},
                status=400,
            )

        try:
            student = request.user.student_profile
        except Exception:
            return Response(
                {
                    "detail": (
                        "Only a student with a student profile "
                        "can scan this QR."
                    )
                },
                status=403,
            )

        session = qr_code.attendance_session

        already_marked = AttendanceRecord.objects.filter(
            attendance_session=session,
            student=student,
        ).exists()

        if already_marked:
            return Response(
                {
                    "detail": (
                        "Your attendance has already been marked "
                        "for this session."
                    )
                },
                status=400,
            )

        record = AttendanceRecord.objects.create(
            attendance_session=session,
            student=student,
            status=AttendanceRecord.Status.PRESENT,
            source=AttendanceRecord.Source.QR,
            marked_by=request.user,
        )

        return Response(
            {
                "detail": "Attendance marked successfully.",
                "record_id": record.id,
                "status": record.status,
            },
            status=201,
        )

class AttendanceSessionBenchViewSet(ModelViewSet):
    serializer_class = AttendanceSessionBenchSerializer
    permission_classes = [AttendancePermission]

    def get_queryset(self):
        queryset = AttendanceSessionBench.objects.all()

        session_id = self.request.query_params.get(
            "attendance_session"
        )

        if session_id:
            queryset = queryset.filter(
                attendance_session_id=session_id
            )

        return queryset

class AttendanceQueryViewSet(ModelViewSet):
    queryset = AttendanceQuery.objects.all()
    serializer_class = AttendanceQuerySerializer
    permission_classes = [AttendanceQueryPermission]
    parser_classes = [
        MultiPartParser,
        FormParser,
        JSONParser,
    ]

    def get_queryset(self):
        user = self.request.user

        is_reviewer = user.role_assignments.filter(
            is_active=True,
            role__in=AttendanceQueryPermission.reviewer_roles,
        ).exists()

        if is_reviewer:
            return AttendanceQuery.objects.all()

        if hasattr(user, "student_profile"):
            return AttendanceQuery.objects.filter(
                student=user.student_profile
            )

        return AttendanceQuery.objects.none()

    def perform_create(self, serializer):
        serializer.save(
            student=self.request.user.student_profile
        )

    @action(detail=True, methods=["post"])
    def review(self, request, pk=None):
        query = self.get_object()
        new_status = request.data.get("status")

        allowed_statuses = {
            AttendanceQuery.Status.APPROVED,
            AttendanceQuery.Status.REJECTED,
        }

        if new_status not in allowed_statuses:
            return Response(
                {
                    "detail": (
                        "Status must be APPROVED or REJECTED."
                    )
                },
                status=400,
            )

        query.status = new_status
        query.reviewed_by = request.user
        query.reviewer_remarks = request.data.get(
            "reviewer_remarks",
            "",
        )
        query.reviewed_at = timezone.now()
        query.save()

        return Response(
            {
                "detail": "Attendance query reviewed successfully.",
                "status": query.status,
            }
        )
