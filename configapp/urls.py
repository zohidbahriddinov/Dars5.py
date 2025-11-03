from django.urls import path
from .views import *
from .models import *


urlpatterns = [
    path('index/', HomeView.as_view(), name='home'),

    path('add_news1/', CategoryCreateView.as_view(), name='add_news1'),
    path('add_news2/', SupplierCreateView.as_view(), name='add_news2'),
    path('add_news3/', ProductCreateView.as_view(), name='add_news3'),
    path('add_news4/', OrderCreateView.as_view(), name='add_news4'),
    path('add_news5/', OrderDetailCreateView.as_view(), name='add_news5'),

    path('category/', CategoryListView.as_view(), name='category'),
    path('supplier/', SupplierListView.as_view(), name='supplier'),
    path('product/', ProductListView.as_view(), name='product'),
    path('order/', OrderListView.as_view(), name='order'),
    path('orderDetail/', OrderDetailListView.as_view(), name='orderDetail'),

    path('delete/order_detail/<int:pk>/', OrderDetailDeleteView.as_view(), name='delete_order_detail'),
    path('delete/order/<int:pk>/', OrderDeleteView.as_view(), name='delete_order'),
    path('delete/product/<int:pk>/', ProductDeleteView.as_view(), name='delete_product'),
    path('delete/category/<int:pk>/', CategoryDeleteView.as_view(), name='delete_category'),
    path('delete/supplier/<int:pk>/', SupplierDeleteView.as_view(), name='delete_supplier'),

    path('Category_update_new/<int:pk>/', CategoryUpdateView.as_view(), name='Category_update_new'),
    path('Order_update_new/<int:pk>/', OrderUpdateView.as_view(), name='Order_update_new'),
    path('OrderDetail_update_new/<int:pk>/', OrderDetailUpdateView.as_view(), name='OrderDetail_update_new'),
    path('Product_update_new/<int:pk>/', ProductUpdateView.as_view(), name='Product_update_new'),
    path('Supplier_update_new/<int:pk>/', SupplierUpdateView.as_view(), name='Supplier_update_new'),
]