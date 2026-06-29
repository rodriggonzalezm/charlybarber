# Charly Barber - sistema de reservas, stock y finanzas

Aplicación Django personalizada para Charly Barber, barbería, piercing y tattoo en Rodhe 1840, Neuquén.

## Funcionalidad

- Landing responsive con identidad Charly Barber.
- Reserva pública por servicio, profesional, fecha y horario.
- Turnos base de una hora y horarios configurables por barbero.
- Bloqueo de dobles reservas a nivel de aplicación y base de datos.
- Múltiples barberos, cada uno con usuario y agenda propia.
- Dueño con acceso a equipo, servicios, stock y finanzas.
- Estados de turno: confirmado, atendido, cancelado y no asistió.
- Confirmación por WhatsApp.
- Módulo de stock para ceras, geles, pomadas y artículos de venta.
- Registro de ingresos, ajustes y ventas con descuento automático de stock.
- Módulo de finanzas con total por barbero, cantidad de cortes y ventas de artículos.
- Panel administrativo Django.
- Suite de pruebas automatizadas.

## Primer inicio

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

1. Abrí `http://127.0.0.1:8000/activar/` y creá el usuario dueño.
2. Ingresá al panel y agregá profesionales.
3. Revisá servicios, precios, horarios y artículos de stock antes de publicar.

Los datos públicos precargados se basan en la presencia pública de Instagram del emprendimiento. Los precios y productos son demostrativos y deben confirmarse con el negocio.

## Producción

Configurar PostgreSQL, HTTPS, dominio, copias de seguridad, email transaccional, política de privacidad y `SECRET_KEY`. Los recordatorios automáticos de WhatsApp requieren Meta WhatsApp Cloud API o un proveedor autorizado.
