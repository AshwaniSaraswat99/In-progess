from .views import Activities_ViewSet,Activities_EditSet
from django.urls import path
urlpatterns = [
    path('Activities/',Activities_ViewSet.as_view(),name='item-list-create'),
    path('Activities/<int:pk>/',Activities_EditSet.as_view(),name='item-put-delete'),
]
