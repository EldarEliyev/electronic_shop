from django.contrib import admin
from .models import Device


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
	list_display = ("name", "brand", "price", "discount_percent", "is_available")
	list_filter = ("brand", "is_available")
	search_fields = ("name", "brand")
