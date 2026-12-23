from rest_framework import status
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView, ListAPIView

from .models import Header, AboutMe, Collaboration, Portfolio
from .serializers import(
    HeaderSerializers,
    AboutMeSerializers,
    CollaborationSerializers,
    PortfolioSerializers
)


class HeaderView(RetrieveAPIView):
    serializer_class = HeaderSerializers

    def get_object(self):
        return Header.objects.last()
    
class AboutMeView(RetrieveAPIView):
    serializer_class = AboutMeSerializers

    def get_object(self):
        return AboutMe.objects.last()

class CollaborationView(ListAPIView):
    serializer_class = CollaborationSerializers
    queryset = Collaboration.objects.all()

class PortfolioView(RetrieveAPIView):
    serializer_class = PortfolioSerializers

    def get_object(self):
        return Portfolio.objects.last()

