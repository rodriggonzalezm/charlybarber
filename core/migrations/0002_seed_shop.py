from django.db import migrations


def seed(apps, schema_editor):
    Shop = apps.get_model("core", "Shop")
    Service = apps.get_model("core", "Service")
    shop = Shop.objects.create(
        name="Charly Barber",
        address="Rodhe 1840, Neuquén",
        phone="2996359238",
        instagram="charlybarber_nqn",
        slot_minutes=60,
    )
    Service.objects.bulk_create(
        [
            Service(
                shop=shop,
                name="Corte clásico",
                description="Corte personalizado, terminaciones precisas y styling.",
                price=12000,
                duration_minutes=60,
            ),
            Service(
                shop=shop,
                name="Corte + barba",
                description="Servicio completo de corte, perfilado y cuidado de barba.",
                price=17000,
                duration_minutes=60,
            ),
            Service(
                shop=shop,
                name="Barba premium",
                description="Perfilado, toalla caliente y terminación profesional.",
                price=10000,
                duration_minutes=60,
            ),
            Service(
                shop=shop,
                name="Piercing / tattoo",
                description="Consulta en local para trabajos personalizados.",
                price=15000,
                duration_minutes=60,
            ),
        ]
    )


def unseed(apps, schema_editor):
    apps.get_model("core", "Shop").objects.filter(name="Charly Barber").delete()


class Migration(migrations.Migration):
    dependencies = [("core", "0001_initial")]
    operations = [migrations.RunPython(seed, unseed)]
