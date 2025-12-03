from django.contrib import admin
from .models import CellPhone, Accessory, Case


@admin.register(CellPhone)
class CellPhoneAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "stock", "updated_at")
    search_fields = ("name",)
    list_filter = ("updated_at",)


@admin.register(Accessory)
class AccessoryAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "stock", "updated_at")
    search_fields = ("name", "category")
    list_filter = ("category", "updated_at")


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ("name", "phone_model", "category", "price", "stock", "updated_at")
    search_fields = ("name", "phone_model", "category")
    list_filter = ("phone_model", "category", "updated_at")
