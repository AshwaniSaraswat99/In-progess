from django.shortcuts import render
from rest_framework import generics
from .models import Activities
from .goal_serializer import Activities_Serializer
# Create your views here.
class Activities_ViewSet(generics.ListCreateAPIView):
    queryset=Activities.objects.all();
    serializer_class=Activities_Serializer

class Activities_EditSet(generics.RetrieveUpdateDestroyAPIView):
    queryset=Activities.objects.all()
    serializer_class=Activities_Serializer