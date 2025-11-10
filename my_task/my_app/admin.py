from django.contrib import admin
from .models import Manufacturer,Car_Model,SerialNumber,Youtube_overview_videos

admin.site.register(Manufacturer)
admin.site.register(Car_Model)
admin.site.register(SerialNumber)
admin.site.register(Youtube_overview_videos)
