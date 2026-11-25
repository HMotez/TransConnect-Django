from rest_framework import viewsets

from ExpeditionApp.models import Expedition
from ExpeditionApp.serializers import ExpeditionSerializer

class ExpeditionViewSet(viewsets.ModelViewSet):
    queryset = Expedition.objects.all()
    serializer_class = ExpeditionSerializer