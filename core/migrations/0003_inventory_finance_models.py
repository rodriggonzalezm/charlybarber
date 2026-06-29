import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("core", "0002_seed_shop"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AlterField(
            model_name="shop",
            name="address",
            field=models.CharField(default="Rodhe 1840, Neuquén", max_length=180),
        ),
        migrations.AlterField(
            model_name="shop",
            name="instagram",
            field=models.CharField(default="charlybarber_nqn", max_length=80),
        ),
        migrations.AlterField(
            model_name="shop",
            name="name",
            field=models.CharField(default="Charly Barber", max_length=120),
        ),
        migrations.AlterField(
            model_name="shop",
            name="phone",
            field=models.CharField(default="2996359238", max_length=30),
        ),
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("category", models.CharField(blank=True, max_length=80)),
                ("sku", models.CharField(blank=True, max_length=50)),
                ("price", models.DecimalField(decimal_places=2, max_digits=10)),
                ("cost", models.DecimalField(decimal_places=2, default=0, max_digits=10)),
                ("current_stock", models.IntegerField(default=0)),
                ("min_stock", models.PositiveIntegerField(default=3)),
                ("active", models.BooleanField(default=True)),
                ("shop", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="products", to="core.shop")),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="ProductSale",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("quantity", models.PositiveIntegerField(default=1)),
                ("unit_price", models.DecimalField(decimal_places=2, max_digits=10)),
                ("sold_at", models.DateTimeField(auto_now_add=True)),
                ("notes", models.CharField(blank=True, max_length=180)),
                ("barber", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="product_sales", to="core.barber")),
                ("product", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="sales", to="core.product")),
                ("shop", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="product_sales", to="core.shop")),
            ],
            options={"ordering": ["-sold_at"]},
        ),
        migrations.CreateModel(
            name="StockMovement",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("movement_type", models.CharField(choices=[("in", "Ingreso"), ("sale", "Venta"), ("adjustment", "Ajuste")], max_length=20)),
                ("quantity", models.IntegerField()),
                ("notes", models.CharField(blank=True, max_length=180)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("created_by", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ("product", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="movements", to="core.product")),
                ("shop", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="stock_movements", to="core.shop")),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
