from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from.models import Device
from.serializers import DeviceSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


class DeviceListCreateView(APIView):

    @swagger_auto_schema(
        operation_description="Butun device list",
        responses={200: DeviceSerializer(many=True)}
    )

    def get(self, request):
        devices = Device.objects.all()
        serializer = DeviceSerializer(devices, many=True)
        return Response(serializer.data)
    
    @swagger_auto_schema(
        operation_description="New create the device",
        request_body=DeviceSerializer,
        responses={201: DeviceSerializer}
    )

    def post(self, request):
        serializer = DeviceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
    
class DeviceDetailView(APIView):

    @swagger_auto_schema(
        operation_description="Device detail",
        responses={200: DeviceSerializer}
    )

    def get(self, request, pk):
        device = get_object_or_404(Device, pk=pk)
        serializer = DeviceSerializer(device)
        return Response(serializer.data)
    
    @swagger_auto_schema(
        operation_description="Full update device",
        request_body=DeviceSerializer
    )

    def put(self, request, pk):
        device = get_object_or_404(Device, pk=pk)
        serializer = DeviceSerializer(device, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
    @swagger_auto_schema(
        operation_description="Partial update device",
        request_body=DeviceSerializer
    )

    def patch(self, request, pk):
        device = get_object_or_404(Device, pk=pk)
        serializer = DeviceSerializer(device, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    

    @swagger_auto_schema(
        operation_description="Delete the device"
    )

    def delete(self, request, pk):
        device = get_object_or_404(Device, pk=pk)
        device.delete()
        return Response(status=204)


class DeviceSearchView(APIView):

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                "keyword",
                openapi.IN_PATH,
                type=openapi.TYPE_STRING

            )
        ],
        operation_description="Ada gore search"
    )

    def get(self, request, keyword):
        devices = Device.objects.filter(name__icontains=keyword)
        serializer = DeviceSerializer(devices, many=True)
        return Response(serializer.data)
    

class DeviceLatestView(APIView):

    @swagger_auto_schema(
        operation_description="Son elave olunan device",
        responses={200: DeviceSerializer}
    )

    def get(self, request):
        device = Device.objects.order_by('-created_at').first()
        if not device:
            return Response({"detail":  "Not found"},  status=404)
        
        serializer = DeviceSerializer(device)
        return Response(serializer.data)
    
class DeviceCountView(APIView):

    swagger_auto_schema(
        operation_description="Device sayi"
    )

    def get(self, request):
        count = Device.objects.count()
        return Response({"count":  count})
    

class DeviceDeleteAllView(APIView):

    @swagger_auto_schema(
        operation_description="Butun device-leri sil"
    )

    def delete(self, request):
        Device.objects.all().delete()
        return Response(status=204)