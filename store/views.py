from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login as auth_login, logout as auth_logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from decimal import Decimal

from .models import Product, Category, Order, OrderItem
from .forms import RegisterForm, LoginForm, CheckoutForm, ProductForm
from . import cart as cart_utils


# ───────────────────────── Storefront ─────────────────────────

def home(request):
    products = Product.objects.all().order_by('-created_at')

    search = request.GET.get('search', '').strip()
    category = request.GET.get('category', '').strip()

    if search:
        products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
    if category:
        products = products.filter(category__name=category)

    paginator = Paginator(products, 8)
    page_obj = paginator.get_page(request.GET.get('page', 1))

    categories = Category.objects.all()

    return render(request, 'store/home.html', {
        'page_obj': page_obj,
        'categories': categories,
        'search': search,
        'current_category': category,
        'total': paginator.count,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})


# ───────────────────────── Auth ─────────────────────────

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        # Use email as username too (simplifies login)
        user = User.objects.create_user(
            username=data['email'], email=data['email'],
            password=data['password'], first_name=data['name']
        )
        auth_login(request, user)
        messages.success(request, f"Welcome, {user.first_name}!")
        return redirect('home')

    return render(request, 'store/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = LoginForm(request.POST or None)
    error = None
    if request.method == 'POST' and form.is_valid():
        email = form.cleaned_data['email']
        password = form.cleaned_data['password']
        user = authenticate(request, username=email, password=password)
        if user:
            auth_login(request, user)
            messages.success(request, "Signed in successfully!")
            return redirect('home')
        else:
            error = "Invalid email or password"

    return render(request, 'store/login.html', {'form': form, 'error': error})


def logout_view(request):
    auth_logout(request)
    return redirect('home')


# ───────────────────────── Cart ─────────────────────────

def cart_view(request):
    items, total = cart_utils.get_cart_items(request)
    return render(request, 'store/cart.html', {'items': items, 'total': total})


def add_to_cart_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    qty = int(request.POST.get('quantity', 1))
    cart_utils.add_to_cart(request, pk, qty)
    messages.success(request, f"{product.name} added to cart")
    return redirect(request.POST.get('next', 'home'))


def update_cart_view(request, pk):
    qty = int(request.POST.get('quantity', 1))
    cart_utils.update_cart_item(request, pk, qty)
    return redirect('cart')


def remove_from_cart_view(request, pk):
    cart_utils.remove_from_cart(request, pk)
    messages.info(request, "Item removed from cart")
    return redirect('cart')


# ───────────────────────── Checkout & Orders ─────────────────────────

@login_required
def checkout_view(request):
    items, total = cart_utils.get_cart_items(request)
    if not items:
        messages.info(request, "Your cart is empty")
        return redirect('home')

    form = CheckoutForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data

        order = Order.objects.create(
            user=request.user,
            total_price=total,
            payment_method=data['payment_method'],
            sh_name=data['sh_name'], sh_street=data['sh_street'],
            sh_city=data['sh_city'], sh_state=data['sh_state'], sh_zip=data['sh_zip'],
        )

        for item in items:
            product = item['product']
            OrderItem.objects.create(
                order=order, product=product, name=product.name,
                price=product.price, quantity=item['quantity'],
                image_url=product.image_url,
            )
            # Reduce stock
            product.stock = max(0, product.stock - item['quantity'])
            product.save()

        cart_utils.clear_cart(request)
        return redirect('order_success', pk=order.pk)

    return render(request, 'store/checkout.html', {'items': items, 'total': total, 'form': form})


@login_required
def order_success(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'store/order_success.html', {'order': order})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/orders.html', {'orders': orders})


# ───────────────────────── Admin panel (custom, simple) ─────────────────────────

def staff_required(user):
    return user.is_authenticated and user.is_staff

@login_required
def admin_dashboard(request):
    if not staff_required(request.user):
        return redirect('home')

    products = Product.objects.all().order_by('-created_at')
    orders = Order.objects.all().order_by('-created_at')
    revenue = sum(o.total_price for o in orders)
    pending = orders.filter(status='pending').count()

    return render(request, 'store/admin_dashboard.html', {
        'products': products,
        'orders': orders,
        'revenue': revenue,
        'pending': pending,
    })


@login_required
def admin_product_form(request, pk=None):
    if not staff_required(request.user):
        return redirect('home')

    product = get_object_or_404(Product, pk=pk) if pk else None

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.cleaned_data
            category, _ = Category.objects.get_or_create(name=data['category_name'])

            if product is None:
                product = Product()

            product.name = data['name']
            product.description = data['description']
            product.price = data['price']
            product.stock = data['stock']
            product.category = category
            if data['image']:
                product.image = data['image']
            product.save()

            messages.success(request, "Product saved")
            return redirect('admin_dashboard')
    else:
        initial = {}
        if product:
            initial = {
                'name': product.name, 'description': product.description,
                'price': product.price, 'stock': product.stock,
                'category_name': product.category.name if product.category else ''
            }
        form = ProductForm(initial=initial)

    return render(request, 'store/admin_product_form.html', {'form': form, 'product': product})


@login_required
def admin_product_delete(request, pk):
    if not staff_required(request.user):
        return redirect('home')
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    messages.success(request, "Product deleted")
    return redirect('admin_dashboard')


@login_required
def admin_order_status(request, pk):
    if not staff_required(request.user):
        return redirect('home')
    order = get_object_or_404(Order, pk=pk)
    order.status = request.POST.get('status', order.status)
    order.save()
    messages.success(request, "Order status updated")
    return redirect('admin_dashboard')
