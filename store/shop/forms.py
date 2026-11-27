from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'stock', 'description', 'image', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'เช่น CTK Covid-19 Ag Rapid Test',
                'required': True,
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': '0.00',
                'step': '0.01',
                'min': '0',
                'required': True,
            }),
            'stock': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'จำนวนสินค้าในสต็อก',
                'min': '0',
                'required': True,
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'ระบุรายละเอียด ข้อมูลจำเพาะ หรือขนาดบรรจุภัณฑ์...',
                'rows': 4,
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-file-input',
                'accept': 'image/*',
                'id': 'productImageInput',
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'toggle-checkbox',
            }),
        }
        labels = {
            'name': 'ชื่อสินค้า',
            'price': 'ราคา (บาท)',
            'stock': 'จำนวนสต็อก',
            'description': 'รายละเอียดสินค้า',
            'image': 'รูปภาพสินค้า',
            'is_active': 'เปิดจำหน่ายทันที',
        }
