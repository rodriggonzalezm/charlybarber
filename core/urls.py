from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("activar/", views.setup, name="setup"),
    path("reservar/", views.booking, name="booking"),
    path("reservar/horarios/", views.slots_api, name="slots_api"),
    path("reserva/<int:pk>/lista/", views.booking_success, name="booking_success"),
    path("panel/", views.dashboard, name="dashboard"),
    path("panel/turnos/<int:pk>/", views.appointment_detail, name="appointment_detail"),
    path("panel/equipo/", views.staff_list, name="staff_list"),
    path("panel/equipo/nuevo/", views.staff_create, name="staff_create"),
    path("panel/horarios/", views.schedule_list, name="schedule_list"),
    path("panel/servicios/", views.service_list, name="service_list"),
    path("panel/servicios/nuevo/", views.service_edit, name="service_create"),
    path("panel/servicios/<int:pk>/", views.service_edit, name="service_edit"),
    path("panel/stock/", views.stock_list, name="stock_list"),
    path("panel/stock/nuevo/", views.product_edit, name="product_create"),
    path("panel/stock/<int:pk>/", views.product_edit, name="product_edit"),
    path("panel/stock/movimiento/", views.stock_movement_create, name="stock_movement_create"),
    path("panel/stock/venta/", views.product_sale_create, name="product_sale_create"),
    path("panel/finanzas/", views.finance_dashboard, name="finance_dashboard"),
]
