from rest_framework import serializers
from .models import Device


class DeviceSerializer(serializers.ModelSerializer):
    discounted_price = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Device
        fields = [
            "id",
            "name",
            "description",
            "price",
            "discount_percent",
            "discounted_price",
            "brand",
            "category",
            "stock_count",
            "power",
            "is_available",
        ]

    def get_discounted_price(self, obj):
        return obj.discounted_price
