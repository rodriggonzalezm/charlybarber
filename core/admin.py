from django.contrib import admin

from .models import (
    Appointment,
    Barber,
    Product,
    ProductSale,
    Service,
    Shop,
    StockMovement,
    WorkSchedule,
)


admin.site.register(
    [Appointment, Barber, Product, ProductSale, Service, Shop, StockMovement, WorkSchedule]
)
