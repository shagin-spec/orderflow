
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from .models import Product, Order, OrderItem, StockMovement


def home(request):
    products = Product.objects.filter(is_active=True)
    orders = Order.objects.prefetch_related(
        'items__product'
    ).order_by('-created_at')

    if request.method == 'POST':
        try:
            product_id = request.POST.get('product')
            quantity = int(request.POST.get('quantity', 0))

            if quantity <= 0:
                messages.error(request, 'Please enter a valid quantity.')
                return redirect('home')

            customer_name = request.POST.get('customer_name', '').strip()
            customer_email = request.POST.get('customer_email', '').strip()
            customer_phone = request.POST.get('customer_phone', '').strip()

            if not all([customer_name, customer_email, customer_phone]):
                messages.error(request, 'Please enter all customer details.')
                return redirect('home')

            with transaction.atomic():
                product = get_object_or_404(
                    Product,
                    id=product_id,
                    is_active=True
                )

                if product.stock < quantity:
                    messages.error(request, 'Insufficient stock.')
                    return redirect('home')

                total = product.price * quantity

                order = Order.objects.create(
                    customer_name=customer_name,
                    customer_email=customer_email,
                    customer_phone=customer_phone,
                    total_amount=total
                )

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    unit_price=product.price
                )

                product.stock -= quantity
                product.save(update_fields=['stock'])

                StockMovement.objects.create(
                    product=product,
                    quantity_change=-quantity,
                    reason=f'Order #{order.id}'
                )

            messages.success(request, 'Order placed successfully!')

        except (ValueError, TypeError):
            messages.error(request, 'Please enter valid order details.')

        return redirect('home')

    return render(request, 'store/home.html', {
        'products': products,
        'orders': orders
    })
