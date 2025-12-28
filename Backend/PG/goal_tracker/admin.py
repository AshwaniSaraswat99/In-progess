from django.contrib import admin
from .models import Activities
# Register your models here.
class Hiddenfield(admin.ModelAdmin):
    list_display = ()
admin.site.register(Activities,Hiddenfield)