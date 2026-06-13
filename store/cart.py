"""
Simple session-based cart.
Cart is stored as: { "product_id": {"quantity": N} } in request.session['cart']
"""
from .models import Product
from decimal import Decimal

def get_cart(request):
    return request.session.get('cart', {})

def save_cart(request, cart):
    request.session['cart'] = cart
    request.session.modified = True

def add_to_cart(request, product_id, quantity=1):
    cart = get_cart(request)
    pid = str(product_id)
    if pid in cart:
        cart[pid]['quantity'] += quantity
    else:
        cart[pid] = {'quantity': quantity}
    save_cart(request, cart)

def update_cart_item(request, product_id, quantity):
    cart = get_cart(request)
    pid = str(product_id)
    if pid in cart:
        if quantity <= 0:
            del cart[pid]
        else:
            cart[pid]['quantity'] = quantity
    save_cart(request, cart)

def remove_from_cart(request, product_id):
    cart = get_cart(request)
    pid = str(product_id)
    if pid in cart:
        del cart[pid]
    save_cart(request, cart)

def clear_cart(request):
    save_cart(request, {})

def get_cart_items(request):
    """Returns list of dicts with full product info + subtotal, plus grand total."""
    cart = get_cart(request)
    items = []
    total = Decimal('0')
    for pid, data in cart.items():
        try:
            product = Product.objects.get(id=pid)
        except Product.DoesNotExist:
            continue
        qty = min(data['quantity'], product.stock) if product.stock > 0 else 0
        if qty < 1:
            continue
        subtotal = product.price * qty
        total += subtotal
        items.append({
            'product': product,
            'quantity': qty,
            'subtotal': subtotal,
        })
    return items, total
