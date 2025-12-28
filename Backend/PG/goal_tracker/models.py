from django.db import models

# Create your models here.
class Activities(models.Model):
    o_name=models.CharField(max_length=200)
    o_desc=models.TextField(null=True,blank=True)
    start_at=models.DateTimeField()
    end_at=models.DateTimeField(null=True, blank=True)
    duration_min=models.IntegerField(blank=True,null=True)
    STATUS_CHOICES = [
        ('incomplete', 'Incomplete'),
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default="Pending")
    o_created_at=models.DateTimeField(auto_now_add=True)

class Goallog(models.Model):
    activity=(models.ForeignKey(Activities,on_delete=models.CASCADE))
    log_date=models.DateField()
    notes=models.TextField(blank=True)
    