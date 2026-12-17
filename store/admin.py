
from django.contrib import admin
from .models import Product, Order, OrderItem, ReturnRequest, Refund, StockMovement

admin.site.register(Product)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(ReturnRequest)
admin.site.register(Refund)
admin.site.register(StockMovement)
