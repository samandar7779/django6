from django.shortcuts import render
from django.http import HttpRequest
from .models import Brand, Car


def home(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    context = {
        'brands': brands,
        'cars': cars,
        'title': "Mashinalar"
    }
    return render(request, 'index.html', context)


def car_detail(request, car_id):
    car = Car.objects.get(id=car_id)
    context = {
        'car': car
    }
    return render(request, 'detail.html', context)


def car_by_brand(request, brand_id):
    brands = Brand.objects.all()
    brand = Brand.objects.get(id=brand_id)
    cars = Car.objects.filter(brand=brand)
    context = {
        'brands': brands,
        'cars': cars,
        'title': brand.name
    }
    return render(request, 'index.html', context)