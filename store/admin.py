from django.contrib import admin
from .models import Fertilizers, Flower, Buyer, Order


@admin.register(Fertilizers)
class FertilizersAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name")
    search_fields = ("name",)
    ordering = ("code",)


@admin.register(Flower)
class FlowerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "passport_number", "color", "fertilizer", "price")
    list_filter = ("color", "fertilizer")
    search_fields = ("name", "passport_number")
    ordering = ("name",)


@admin.register(Buyer)
class BuyerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "surname", "phone_number", "email", "address")
    search_fields = ("name", "surname", "email", "phone_number")
    ordering = ("email",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "buyer", "flower")
    list_filter = ("buyer",)
    search_fields = ("buyer__name", "flower__name")
