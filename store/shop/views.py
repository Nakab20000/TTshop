from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from .models import Product, ContactMessage
from .forms import ProductForm

# View 1: หน้าแรก (Home) -> /
def home_view(request):
    db_products = Product.objects.filter(is_active=True).order_by('-created_at')
    context = {
        'current_page': 'home',
        'db_products': db_products,
    }
    return render(request, 'home.html', context)

# View 2: หน้าสินค้าทั้งหมด (Products) -> /products/
def products_view(request):
    query = request.GET.get('q', '').strip()

    db_products = Product.objects.filter(is_active=True)
    if query:
        db_products = db_products.filter(name__icontains=query)

    context = {
        'current_page': 'products',
        'db_products': db_products,
        'query': query,
        'total_count': db_products.count(),
    }
    return render(request, 'products.html', context)

# View 3: หน้าเกี่ยวกับเรา (About Us) -> /about/
def about_view(request):
    context = {
        'current_page': 'about',
    }
    return render(request, 'about.html', context)

# View 4: หน้าติดต่อเรา (Contact Us) -> /contact/
def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if not name or not email or not message:
            messages.error(request, 'กรุณากรอกชื่อ, อีเมล และข้อความให้ครบถ้วน')
        else:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=phone,
                subject=subject or 'ติดต่อสอบถามทั่วไป',
                message=message,
            )
            messages.success(request, f'ขอบคุณคุณ {name} ทางเราได้รับข้อความของท่านเรียบร้อยแล้ว เจ้าหน้าที่จะติดต่อกลับโดยเร็วที่สุดครับ')
            return redirect('contact')

    context = {
        'current_page': 'contact',
    }
    return render(request, 'contact.html', context)

# Admin Views
def admin_login_view(request):
    next_url = request.GET.get('next') or request.POST.get('next') or '/admin-add-product/'

    if request.user.is_authenticated and (request.user.is_staff or request.user.is_superuser):
        return redirect(next_url)

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        remember = request.POST.get('remember')

        if not username or not password:
            messages.error(request, 'กรุณากรอกชื่อผู้ใช้และรหัสผ่านให้ครบถ้วน')
            return render(request, 'admin_login.html', {'next': next_url, 'username': username})

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if not user.is_active:
                messages.error(request, 'บัญชีผู้ใช้นี้ถูกระงับการใช้งาน กรุณาติดต่อผู้ดูแลระบบ')
            elif not (user.is_staff or user.is_superuser):
                messages.error(request, 'คุณไม่มีสิทธิ์เข้าถึงส่วนของผู้ดูแลระบบ (สำหรับเจ้าหน้าที่/แอดมินเท่านั้น)')
            else:
                auth_login(request, user)
                if not remember:
                    request.session.set_expiry(0)
                else:
                    request.session.set_expiry(1209600)
                return redirect(next_url)
        else:
            messages.error(request, 'ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง กรุณาตรวจสอบอีกครั้ง')

    return render(request, 'admin_login.html', {'next': next_url})

def admin_logout_view(request):
    auth_logout(request)
    messages.info(request, 'คุณได้ออกจากระบบเรียบร้อยแล้ว')
    return redirect('admin_login')

def admin_add_product_view(request):
    if not request.user.is_authenticated:
        return redirect(f"/admin-login/?next={request.path}")
    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, 'คุณไม่มีสิทธิ์เข้าถึงส่วนนี้ (สำหรับแอดมินเท่านั้น)')
        return redirect('home')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'เพิ่มสินค้า "{product.name}" สำเร็จเรียบร้อยแล้ว!')
            return redirect('admin_add_product')
        else:
            messages.error(request, 'เกิดข้อผิดพลาด กรุณาตรวจสอบข้อมูลที่กรอก')
    else:
        form = ProductForm(initial={'stock': 10, 'is_active': True})

    products = Product.objects.all().order_by('-created_at')
    total_products = products.count()
    active_products = products.filter(is_active=True).count()

    return render(request, 'admin_add_product.html', {
        'form': form,
        'products': products,
        'total_products': total_products,
        'active_products': active_products,
    })

def admin_delete_product_view(request, product_id):
    if not request.user.is_authenticated or not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, 'คุณไม่มีสิทธิ์ดำเนินการนี้')
        return redirect('home')

    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)
        name = product.name
        product.delete()
        messages.success(request, f'ลบสินค้า "{name}" สำเร็จเรียบร้อยแล้ว')

    return redirect('admin_add_product')
