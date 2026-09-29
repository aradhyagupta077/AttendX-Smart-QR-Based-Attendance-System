from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    AttendanceRecordViewSet,
    AttendanceSessionBenchViewSet,
    AttendanceSessionViewSet,
    AttendanceQueryViewSet,
    ScanQRCodeView,
)


router = DefaultRouter()

router.register(
    "sessions",
    AttendanceSessionViewSet,
    basename="attendance-session",
)

router.register(
    "records",
    AttendanceRecordViewSet,
    basename="attendance-record",
)

router.register(
    "session-benches",
    AttendanceSessionBenchViewSet,
    basename="attendance-session-bench",
)

router.register(
    "queries",
    AttendanceQueryViewSet,
    basename="attendance-query",
)

urlpatterns = [
    path(
        "scan/",
        ScanQRCodeView.as_view(),
        name="scan-qr",
    ),
]

urlpatterns += router.urls
