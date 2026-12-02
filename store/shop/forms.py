from django import forms
from .models import Category, Product


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        widgets = {'name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'ชื่อหมวดหมู่'})}
        labels = {'name': 'ชื่อหมวดหมู่'}

class ProductForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Category.objects.none(),
        required=False,
        empty_label="เลือกหมวดหมู่",
        widget=forms.Select(attrs={'class': 'form-input'}),
        label="หมวดหมู่",
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['category'].queryset = Category.objects.all()

    class Meta:
        model = Product
        fields = ['name', 'category', 'description', 'image', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'เช่น CTK Covid-19 Ag Rapid Test',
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
            'category': 'หมวดหมู่',
            'description': 'รายละเอียดสินค้า',
            'image': 'รูปภาพสินค้า',
            'is_active': 'เปิดจำหน่ายทันที',
        }
