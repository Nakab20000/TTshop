from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Product, ContactMessage

class ShopViewsTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.admin_user = User.objects.create_user(
            username='adminuser',
            password='Password123!',
            is_staff=True,
            is_superuser=True
        )
        self.regular_user = User.objects.create_user(
            username='regularuser',
            password='Password123!',
            is_staff=False,
            is_superuser=False
        )

    # 1. Test Home Page (/)
    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')
        self.assertContains(response, 'TT Diagnostics Company Limited')
        # Check that Admin Login is in the footer
        self.assertContains(response, 'เข้าสู่ระบบแอดมิน')

    # 2. Test Products Page (/products/)
    def test_products_page(self):
        response = self.client.get(reverse('products'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'products.html')
        self.assertContains(response, 'CTK Covid-19 Ag Rapid Test')
        self.assertContains(response, 'Flowflex')

    def test_products_search(self):
        response = self.client.get(reverse('products') + '?q=Dengue')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dengue')

    # 3. Test About Page (/about/)
    def test_about_page(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'about.html')
        self.assertContains(response, 'เกี่ยวกับเรา (About Us)')
        self.assertContains(response, 'วิสัยทัศน์ (Vision)')

    # 4. Test Contact Page (/contact/)
    def test_contact_page_get(self):
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'contact.html')
        self.assertContains(response, 'ติดต่อเรา (Contact Us)')

    def test_contact_page_post(self):
        response = self.client.post(reverse('contact'), {
            'name': 'สมชาย ทดสอบ',
            'email': 'somchai@test.com',
            'phone': '0812345678',
            'subject': 'สอบถามราคา',
            'message': 'ต้องการสั่งซื้อชุดตรวจ COVID-19 จำนวน 20 กล่อง'
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)
        msg = ContactMessage.objects.first()
        self.assertEqual(msg.name, 'สมชาย ทดสอบ')
        self.assertEqual(msg.email, 'somchai@test.com')

    # 5. Admin Login & Logout Tests
    def test_admin_login_page_renders(self):
        response = self.client.get(reverse('admin_login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'admin_login.html')

    def test_admin_login_staff(self):
        response = self.client.post(reverse('admin_login'), {
            'username': 'adminuser',
            'password': 'Password123!'
        })
        self.assertEqual(response.status_code, 302)

    def test_admin_add_product(self):
        self.client.login(username='adminuser', password='Password123!')
        response = self.client.post(reverse('admin_add_product'), {
            'name': 'Test New Rapid Test Kit',
            'price': '1250.00',
            'stock': 15,
            'description': 'รายละเอียดชุดตรวจทดสอบ',
            'is_active': True
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Product.objects.count(), 1)
        self.assertEqual(Product.objects.first().name, 'Test New Rapid Test Kit')
