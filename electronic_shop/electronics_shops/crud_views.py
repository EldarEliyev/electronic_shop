from django.shortcuts import render, redirect, get_object_or_404
from .models import Device
from .forms import DeviceForm
from .tasks import send_created_device_email

def device_list(request):
    # support search via ?q=term
    q = request.GET.get('q', '').strip()
    if q:
        devices = Device.objects.filter(name__icontains=q)
    else:
        devices = Device.objects.all()
    return render(request, "electronics_shops/device_list.html", {"devices": devices, "q": q})

def create_device(request):
    if request.method == "POST":
        form = DeviceForm(request.POST, request.FILES)
        if form.is_valid():
            device = form.save()
            send_created_device_email.delay(device.name)
            return redirect("device_list")
    else:
        form = DeviceForm()
    return render(request, "electronics_shops/create_device.html", {"form": form})

def update_device(request, pk):
    device = get_object_or_404(Device, pk=pk)
    if request.method == "POST":
        form = DeviceForm(request.POST, request.FILES, instance=device)
        if form.is_valid():
            form.save()
            return redirect("device_list")
    else:
        form = DeviceForm(instance=device)
    return render(request, "electronics_shops/update_device.html", {"form": form})

def delete_device(request,  pk):
    device = get_object_or_404(Device, pk=pk)
    if request.method == "POST":
        device.delete()
        return redirect("device_list")
    return render(request, "electronics_shops/delete_device.html", {"device": device})

