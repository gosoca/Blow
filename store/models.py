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
    category = models.CharField(max_length=60, blank=True)
    image = models.ImageField(upload_to="products/accessories/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.category})"


class Case(TimeStampedModel):
    name = models.CharField(max_length=120)
    phone_model = models.CharField(max_length=120, blank=True)
    category = models.CharField(max_length=60, blank=True, default="")
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="products/cases/", blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.phone_model})"
