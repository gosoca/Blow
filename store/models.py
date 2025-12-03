from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class CellPhone(TimeStampedModel):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="products/cellphones/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.stock})"


class Accessory(TimeStampedModel):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    ACCESSORY_CATEGORY_CHOICES = (
        ("cargadores", "Cargadores"),
        ("auriculares", "Auriculares"),
        ("parlantes", "Parlantes"),
        ("otros", "Otros"),
    )
    category = models.CharField(max_length=60, blank=True, choices=ACCESSORY_CATEGORY_CHOICES)
    image = models.ImageField(upload_to="products/accessories/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.category})"


class Case(TimeStampedModel):
    name = models.CharField(max_length=120)
    phone_model = models.CharField(max_length=120, blank=True)
    CASE_CATEGORY_CHOICES = (
        ("magsafe", "MagSafe"),
        ("silicon case", "Silicon Case"),
        ("otras", "Otras"),
    )
    category = models.CharField(max_length=60, blank=True, default="", choices=CASE_CATEGORY_CHOICES)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="products/cases/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.phone_model})"
