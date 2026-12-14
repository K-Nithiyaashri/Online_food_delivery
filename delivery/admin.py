from django.contrib import admin

# Register your models here.
# from django.contrib import admin
from .models import DeliveryPartner, Delivery

admin.site.register(DeliveryPartner)
admin.site.register(Delivery)
