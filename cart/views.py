import qrcode
import io
import base64
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from products.models import Product
from .models import CartItem, Order, OrderItem


@login_required
def cart_view(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    total = sum(item.get_total() for item in items)
    return render(request, 'cart/cart.html', {'items': items, 'total': total})


@login_required
def add_to_cart(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, pk=product_id)
        quantity = int(request.POST.get('quantity', 1))

        item, created = CartItem.objects.get_or_create(
            user=request.user, product=product,
            defaults={'quantity': 0}
        )
        new_qty = item.quantity + quantity

        if new_qty > product.stock:
            messages.error(request, f'สต็อกไม่พอ! "{product.name}" เหลือเพียง {product.stock} ชิ้น (ในตะกร้ามี {item.quantity} แล้ว)')
            return redirect('shop_products')

        item.quantity = new_qty
        item.save()
        messages.success(request, f'เพิ่ม "{product.name}" x{quantity} ลงตะกร้าแล้ว')
    return redirect('shop_products')


@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, pk=item_id, user=request.user)
    if request.method == 'POST':
        item.delete()
    return redirect('cart_view')


@login_required
def update_cart(request, item_id):
    item = get_object_or_404(CartItem, pk=item_id, user=request.user)
    qty = int(request.POST.get('quantity', 1))

    if qty > item.product.stock:
        messages.error(request, f'สต็อกไม่พอ! "{item.product.name}" เหลือเพียง {item.product.stock} ชิ้น')
        return redirect('cart_view')

    if qty > 0:
        item.quantity = qty
        item.save()
    else:
        item.delete()
    return redirect('cart_view')


@login_required
def checkout(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    if not items:
        return redirect('cart_view')

    # เช็คสต็อกก่อนชำระเงิน
    for item in items:
        if item.quantity > item.product.stock:
            messages.error(request, f'สต็อกไม่พอ! "{item.product.name}" เหลือเพียง {item.product.stock} ชิ้น')
            return redirect('cart_view')

    total = sum(item.get_total() for item in items)

    qr = qrcode.make(f"GlowUp Payment: {total} THB - User: {request.user.username}")
    buffer = io.BytesIO()
    qr.save(buffer, format='PNG')
    qr_base64 = base64.b64encode(buffer.getvalue()).decode()

    return render(request, 'cart/checkout.html', {
        'items': items,
        'total': total,
        'qr_code': qr_base64,
    })


@login_required
def confirm_payment(request):
    if request.method == 'POST':
        items = CartItem.objects.filter(user=request.user).select_related('product')
        if not items:
            return redirect('home')

        # เช็คสต็อกอีกครั้งก่อนยืนยัน
        for item in items:
            if item.quantity > item.product.stock:
                messages.error(request, f'สต็อกไม่พอ! "{item.product.name}" เหลือเพียง {item.product.stock} ชิ้น')
                return redirect('cart_view')

        total = sum(item.get_total() for item in items)
        order = Order.objects.create(user=request.user, total_price=total, status='paid')

        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price,
            )
            item.product.stock -= item.quantity
            item.product.save()

        items.delete()
        return redirect('order_detail', order_id=order.pk)


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product')
    return render(request, 'cart/my_orders.html', {'orders': orders})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)
    return render(request, 'cart/order_detail.html', {'order': order})

    return redirect('checkout')
