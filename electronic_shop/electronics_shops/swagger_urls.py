from django.urls import path
from .swagger_views import (
    DeviceListCreateView,
    DeviceDetailView,
    DeviceSearchView,
    DeviceLatestView,
    DeviceCountView,
    DeviceDeleteAllView,
)

urlpatterns = [
    # list + create
    path('devices/', DeviceListCreateView.as_view(), name='device_list_create'),

    # detail / update / delete
    path('devices/<int:pk>/', DeviceDetailView.as_view(), name='device_detail'),
    
    # search
    path('devices/search/<str:keyword>/', DeviceSearchView.as_view(), name='device_search'),

    # latest
    path('devices/latest/', DeviceLatestView.as_view(), name='device_latest'),

    # count
    path('devices/count/', DeviceCountView.as_view(), name='device_count'),

    # delete all
    path('devices/delete-all/', DeviceDeleteAllView.as_view(), name='device_delete_all'),
]
