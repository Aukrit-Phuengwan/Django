from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Q
from .models import Product
from cart.models import Order

is_admin = user_passes_test(lambda u: u.is_superuser, login_url='/accounts/admin-login/')


# --- Shop views (customer) ---

def home(request):
    featured_products = Product.objects.filter(stock__gt=0)[:4]
    return render(request, 'shop/home.html', {'featured_products': featured_products})


def shop_products(request):
    products = Product.objects.all()
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    if query:
        products = products.filter(Q(name__icontains=query) | Q(brand__icontains=query))
    if category:
        products = products.filter(category=category)
    return render(request, 'shop/products.html', {
        'products': products,
        'query': query,
        'selected_category': category,
        'category_choices': Product.CATEGORY_CHOICES,
    })


# --- Admin views ---

@login_required(login_url='/accounts/admin-login/')
@is_admin
def admin_dashboard(request):
    products = Product.objects.all()
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    if query:
        products = products.filter(Q(name__icontains=query) | Q(brand__icontains=query))
    if category:
        products = products.filter(category=category)
    return render(request, 'products/admin_list.html', {
        'products': products,
        'query': query,
        'selected_category': category,
        'category_choices': Product.CATEGORY_CHOICES,
    })


@login_required(login_url='/accounts/admin-login/')
@is_admin
def product_create(request):
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST['name'],
            brand=request.POST['brand'],
            category=request.POST['category'],
            description=request.POST.get('description', ''),
            price=request.POST['price'],
            stock=request.POST['stock'],
            image=request.FILES.get('image'),
        )
        return redirect('admin_dashboard')
    return render(request, 'products/product_form.html', {
        'category_choices': Product.CATEGORY_CHOICES,
    })


@login_required(login_url='/accounts/admin-login/')
@is_admin
def product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.name = request.POST['name']
        product.brand = request.POST['brand']
        product.category = request.POST['category']
        product.description = request.POST.get('description', '')
        product.price = request.POST['price']
        product.stock = request.POST['stock']
        if request.FILES.get('image'):
            product.image = request.FILES['image']
        product.save()
        return redirect('admin_dashboard')
    return render(request, 'products/product_form.html', {
        'product': product,
        'category_choices': Product.CATEGORY_CHOICES,
    })


@login_required(login_url='/accounts/admin-login/')
@is_admin
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
    return redirect('admin_dashboard')


@login_required(login_url='/accounts/admin-login/')
@is_admin
def admin_orders(request):
    orders = Order.objects.all().select_related('user').prefetch_related('items__product')
    status_filter = request.GET.get('status', '')
    if status_filter:
        orders = orders.filter(status=status_filter)
    return render(request, 'products/admin_orders.html', {
        'orders': orders,
        'selected_status': status_filter,
        'status_choices': Order.STATUS_CHOICES,
    })


@login_required(login_url='/accounts/admin-login/')
@is_admin
def admin_order_update(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.status = request.POST['status']
        order.tracking_number = request.POST.get('tracking_number', '')
        order.save()
    return redirect('admin_orders')
