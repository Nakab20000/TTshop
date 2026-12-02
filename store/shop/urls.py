from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('TTdiag/', views.home_view, name='ttdiag'),
    path('products/', views.products_view, name='products'),
    path('about/', views.about_view, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('admin-login/', views.admin_login_view, name='admin_login'),
    path('admin-logout/', views.admin_logout_view, name='admin_logout'),
    path('admin-add-product/', views.admin_add_product_view, name='admin_add_product'),
    path('admin-edit-product/<int:product_id>/', views.admin_edit_product_view, name='admin_edit_product'),
    path('admin-delete-product/<int:product_id>/', views.admin_delete_product_view, name='admin_delete_product'),
]
