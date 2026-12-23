from rest_framework import serializers

from .models import Header, Portfolio, AboutMe, Collaboration



class HeaderSerializers(serializers.ModelSerializer):
    class Meta:
        model = Header
        fields = "__all__"

class AboutMeSerializers(serializers.ModelSerializer):
    class Meta:
        model = AboutMe
        fields = "__all__"

class PortfolioSerializers(serializers.ModelSerializer):
    class Meta:
        model = Portfolio
        fields = "__all__"

class CollaborationSerializers(serializers.ModelSerializer):
    class Meta:
        model = Header
        fields = "__all__"