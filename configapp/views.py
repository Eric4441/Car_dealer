from django.contrib.auth import authenticate,login
from django.template.context_processors import request
from pyexpat.errors import messages

from .models import *
from django.shortcuts import render, get_object_or_404,redirect
from django.http import HttpResponse
from reportlab.pdfgen import canvas
import qrcode
from io import BytesIO
from reportlab.lib.utils import ImageReader

def index(request):
    return render(request, 'index.html')

def about(request):   # Biz haqimizda
    avtosalonlar = Avtosalon.objects.all()
    return render(request, 'about.html', {'avtosalonlar': avtosalonlar})
def cars(request):    # Mashinalar ro‘yxati
    cars = Category.objects.all()
    return render(request, 'cars.html', {'cars': cars})

def car_details(request, pk):
    car = get_object_or_404(Category, pk=pk)   # Category modelidan olamiz
    infos = info.objects.filter(model=car)     # Shu mashinaga bog‘langan info’lar

    return render(request, 'car_details.html', {
        'car': car,
        'info': infos
    })

# def download_car_info(request, pk):
#     car = get_object_or_404(Category, pk=pk)
#     infos = info.objects.filter(model=car)
#
#     # PDF fayl javob qilish
#     response = HttpResponse(content_type='application/pdf')
#     response['Content-Disposition'] = f'attachment; filename="{car.brand}_{car.model}.pdf"'
#
#     p = canvas.Canvas(response)
#     p.setFont("Helvetica-Bold", 14)
#     p.drawString(100, 800, f"{car.brand} {car.model} ({car.year})")
#     p.setFont("Helvetica", 12)
#     p.drawString(100, 780, f"Narxi: {car.price} USD")
#
#     y = 750
#     for i in infos:
#         p.drawString(100, y, f"Acceleration: {i.accelaration}")
#         y -= 20
#         p.drawString(100, y, f"Horse Power: {i.horse_power}")
#         y -= 20
#         p.drawString(100, y, f"Petrol Type: {i.petrol_type}")
#         y -= 20
#         p.drawString(100, y, f"Fuel Consumption: {i.fuel_consuption}")
#         y -= 40
#
#     p.showPage()
#     p.save()
#     return response
def download_car_info(request, pk):
    car = get_object_or_404(Category, pk=pk)
    infos = info.objects.filter(model=car)

    # PDF response yaratish
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{car.brand}_{car.model}.pdf"'

    p = canvas.Canvas(response)
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, 800, f"{car.brand} {car.model} ({car.year})")
    p.setFont("Helvetica", 12)
    p.drawString(100, 780, f"Narxi: {car.price} USD")

    y = 750
    for i in infos:
        p.drawString(100, y, f"Acceleration: {i.accelaration}")
        y -= 20
        p.drawString(100, y, f"Horse Power: {i.horse_power}")
        y -= 20
        p.drawString(100, y, f"Petrol Type: {i.petrol_type}")
        y -= 20
        p.drawString(100, y, f"Fuel Consumption: {i.fuel_consuption}")
        y -= 40

    # === QR kod qo‘shish ===
    qr_data = f"{car.brand} {car.model} ({car.year}) - Narxi: {car.price} USD"
    qr = qrcode.make(qr_data)

    buffer = BytesIO()
    qr.save(buffer, format="PNG")
    buffer.seek(0)
    qr_image = ImageReader(buffer)

    # QR kodni PDF ichiga chizish
    p.drawImage(qr_image, 400, 700, width=120, height=120)  # (x, y, width, height)

    p.showPage()
    p.save()
    return response



