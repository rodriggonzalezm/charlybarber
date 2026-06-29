from django.db import migrations


def seed_products(apps, schema_editor):
    Shop = apps.get_model("core", "Shop")
    Product = apps.get_model("core", "Product")
    shop = Shop.objects.filter(name="Charly Barber").first() or Shop.objects.first()
    if not shop:
        return
    Product.objects.bulk_create(
        [
            Product(shop=shop, name="Cera matte", category="Styling", sku="CERA-MATTE", price=8500, cost=4200, current_stock=12, min_stock=4),
            Product(shop=shop, name="Gel fijación fuerte", category="Styling", sku="GEL-FUERTE", price=6500, cost=3100, current_stock=10, min_stock=3),
            Product(shop=shop, name="Pomada brillo", category="Styling", sku="POM-BRILLO", price=9000, cost=4700, current_stock=8, min_stock=3),
            Product(shop=shop, name="After shave", category="Cuidado", sku="AFTER-SHAVE", price=7800, cost=3900, current_stock=6, min_stock=2),
            Product(shop=shop, name="Aceite para barba", category="Barba", sku="ACEITE-BARBA", price=9500, cost=5000, current_stock=5, min_stock=2),
        ]
    )


def unseed_products(apps, schema_editor):
    Product = apps.get_model("core", "Product")
    Product.objects.filter(sku__in=["CERA-MATTE", "GEL-FUERTE", "POM-BRILLO", "AFTER-SHAVE", "ACEITE-BARBA"]).delete()


class Migration(migrations.Migration):
    dependencies = [("core", "0003_inventory_finance_models")]
    operations = [migrations.RunPython(seed_products, unseed_products)]
