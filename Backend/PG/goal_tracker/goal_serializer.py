from rest_framework import serializers
from .models import Activities

class Activities_Serializer(serializers.ModelSerializer):
    class Meta:
        model= Activities
        fields='__all__'