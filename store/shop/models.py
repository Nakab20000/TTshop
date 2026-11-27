from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name="ชื่อสินค้า")
    description = models.TextField(blank=True, verbose_name="รายละเอียดสินค้า")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="ราคา (บาท)")
    stock = models.PositiveIntegerField(default=0, verbose_name="จำนวนในสต็อก")
    image = models.FileField(upload_to='products/', blank=True, null=True, verbose_name="รูปภาพสินค้า")
    is_active = models.BooleanField(default=True, verbose_name="เปิดจำหน่าย")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="วันที่เพิ่ม")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="วันที่แก้ไขล่าสุด")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "สินค้า"
        verbose_name_plural = "รายการสินค้า"

    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    name = models.CharField(max_length=150, verbose_name="ชื่อผู้ติดต่อ")
    email = models.EmailField(verbose_name="อีเมล")
    phone = models.CharField(max_length=50, blank=True, verbose_name="เบอร์โทรศัพท์")
    subject = models.CharField(max_length=200, verbose_name="หัวข้อ")
    message = models.TextField(verbose_name="ข้อความ")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="วันที่ส่ง")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "ข้อความติดต่อ"
        verbose_name_plural = "ข้อความติดต่อทั้งหมด"

    def __str__(self):
        return f"{self.name} ({self.email}): {self.subject}"
