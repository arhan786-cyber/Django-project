from django.contrib import admin

# Register your models here.
from ourservice.models import Service
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('service_title', 'service_desc', 'service_read_link', 'service_image')
admin.site.register(Service)