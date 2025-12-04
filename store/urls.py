from django.urls import path
from . import views

urlpatterns = [
    path("", views.get_all_flowers, name="flower_store"),
    path("flower/<int:flower_id>/", views.flower_detail, name="flower_detail"),
    path("order/<int:flower_id>/", views.order_flower, name="order_flower"),
    path("order/form/", views.order_form, name="order_form"),
    path("order/success/", views.order_success, name="order_success"),
]
