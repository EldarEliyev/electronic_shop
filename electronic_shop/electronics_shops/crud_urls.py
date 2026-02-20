from django.urls import path, include 
from.crud_views import device_list, create_device, update_device, delete_device

urlpatterns = [
    path("devices/",  device_list,  name="device_list"),
    path("create_device/",  create_device,  name="create_device"),
    path("update_device/<int:pk>/",  update_device,  name="update_device"),
    path("delete_device/<int:pk>/",  delete_device,  name="delete_device"),
]

