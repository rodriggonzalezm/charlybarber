from datetime import date

from django import forms
from django.contrib.auth.models import User

from .models import (
    Appointment,
    Barber,
    Product,
    ProductSale,
    Service,
    StockMovement,
    WorkSchedule,
)


class SetupForm(forms.Form):
    username = forms.CharField(label="Usuario administrador")
    email = forms.EmailField(label="Email")
    password = forms.CharField(label="Contraseña", widget=forms.PasswordInput)
    display_name = forms.CharField(label="Nombre visible", initial="Charly")

    def clean_username(self):
        v = self.cleaned_data["username"]
        if User.objects.filter(username=v).exists():
            raise forms.ValidationError("Ese usuario ya existe.")
        return v


class BookingForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            "service",
            "barber",
            "date",
            "start_time",
            "customer_name",
            "customer_phone",
            "customer_email",
            "notes",
        ]
        labels = {
            "service": "Servicio",
            "barber": "Profesional",
            "date": "Fecha",
            "start_time": "Horario",
            "customer_name": "Tu nombre",
            "customer_phone": "WhatsApp",
            "customer_email": "Email (opcional)",
            "notes": "¿Querés contarnos algo?",
        }
        widgets = {
            "date": forms.DateInput(attrs={"type": "date", "min": ""}),
            "start_time": forms.Select(choices=[]),
            "notes": forms.TextInput(attrs={"placeholder": "Ej: degradé bajo"}),
        }

    def __init__(self, *a, shop=None, **kw):
        super().__init__(*a, **kw)
        self.shop = shop
        self.fields["service"].queryset = shop.services.filter(active=True)
        self.fields["barber"].queryset = shop.barbers.filter(active=True)
        self.fields["start_time"].widget.choices = [("", "Elegí fecha y profesional")]
        if self.data.get("start_time"):
            self.fields["start_time"].widget.choices = [
                (self.data["start_time"], self.data["start_time"])
            ]

    def clean(self):
        data = super().clean()
        if data.get("date") and data["date"] < date.today():
            self.add_error("date", "Elegí una fecha futura.")
        return data


class StaffForm(forms.Form):
    display_name = forms.CharField(label="Nombre visible")
    username = forms.CharField(label="Usuario")
    email = forms.EmailField(label="Email", required=False)
    password = forms.CharField(label="Contraseña inicial", widget=forms.PasswordInput)
    phone = forms.CharField(label="Teléfono", required=False)
    bio = forms.CharField(label="Especialidad", required=False)

    def clean_username(self):
        v = self.cleaned_data["username"]
        if User.objects.filter(username=v).exists():
            raise forms.ValidationError("Ese usuario ya existe.")
        return v


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ["name", "description", "price", "duration_minutes", "active"]
        labels = {
            "name": "Servicio",
            "description": "Descripción",
            "price": "Precio",
            "duration_minutes": "Duración (minutos)",
            "active": "Disponible",
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "category", "sku", "price", "cost", "current_stock", "min_stock", "active"]
        labels = {
            "name": "Artículo",
            "category": "Categoría",
            "sku": "Código interno",
            "price": "Precio de venta",
            "cost": "Costo",
            "current_stock": "Stock actual",
            "min_stock": "Alerta desde",
            "active": "Disponible para venta",
        }


class StockMovementForm(forms.ModelForm):
    class Meta:
        model = StockMovement
        fields = ["product", "movement_type", "quantity", "notes"]
        labels = {
            "product": "Artículo",
            "movement_type": "Movimiento",
            "quantity": "Cantidad",
            "notes": "Notas",
        }
        help_texts = {"quantity": "Usá valores positivos para ingresos y negativos para ajustes de baja."}

    def __init__(self, *args, shop=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["product"].queryset = shop.products.order_by("name")


class ProductSaleForm(forms.ModelForm):
    class Meta:
        model = ProductSale
        fields = ["product", "barber", "quantity", "unit_price", "notes"]
        labels = {
            "product": "Artículo",
            "barber": "Vendido por",
            "quantity": "Cantidad",
            "unit_price": "Precio unitario",
            "notes": "Notas",
        }

    def __init__(self, *args, shop=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["product"].queryset = shop.products.filter(active=True).order_by("name")
        self.fields["barber"].queryset = shop.barbers.filter(active=True).order_by("display_name")

    def clean(self):
        data = super().clean()
        product = data.get("product")
        quantity = data.get("quantity") or 0
        if product and quantity > product.current_stock:
            self.add_error("quantity", f"Stock insuficiente. Disponible: {product.current_stock}.")
        return data


class WorkScheduleForm(forms.Form):
    barber = forms.ModelChoiceField(label="Profesional", queryset=Barber.objects.none(), required=False)
    weekday = forms.ChoiceField(label="Día", choices=WorkSchedule.DAYS)
    start_time = forms.TimeField(label="Desde", widget=forms.TimeInput(attrs={"type": "time"}))
    end_time = forms.TimeField(label="Hasta", widget=forms.TimeInput(attrs={"type": "time"}))
    active = forms.BooleanField(label="Horario activo", required=False, initial=True)

    def __init__(self, *args, shop=None, current_barber=None, is_owner=False, **kwargs):
        super().__init__(*args, **kwargs)
        self.shop = shop
        self.current_barber = current_barber
        self.is_owner = is_owner
        if is_owner:
            self.fields["barber"].queryset = shop.barbers.filter(active=True).order_by("display_name")
            self.fields["barber"].required = True
        else:
            self.fields.pop("barber")

    def clean(self):
        data = super().clean()
        start = data.get("start_time")
        end = data.get("end_time")
        if start and end and start >= end:
            raise forms.ValidationError("La hora de inicio debe ser menor que la hora de fin.")
        return data

    def get_barber(self):
        if self.is_owner:
            return self.cleaned_data["barber"]
        return self.current_barber


class AppointmentStatusForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ["status", "notes"]
