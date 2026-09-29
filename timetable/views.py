from rest_framework.viewsets import ModelViewSet

from organizations.permissions import OrganizationScopedPermission

from .models import TimetableEntry
from .serializers import TimetableEntrySerializer


class TimetableEntryViewSet(ModelViewSet):
    queryset = TimetableEntry.objects.all()
    serializer_class = TimetableEntrySerializer
    permission_classes = [OrganizationScopedPermission]
