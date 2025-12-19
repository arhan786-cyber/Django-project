from django.db import models

# Create your models here.
class Service(models.Model):
    service_title = models.CharField(max_length=150)
    service_desc = models.TextField()
    service_read_link = models.CharField(max_length=150)
    service_image = models.FileField(upload_to='services/', null=True, blank=True)