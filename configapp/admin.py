from django.contrib import admin
from .models import *

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_id', 'category_name', 'desciption', 'picture')
    list_display_links = ('category_name',)
    search_fields = ('category_name', 'desciption')

class SupplierAdmin(admin.ModelAdmin):
    list_display = ('supplier_id', 'company_name', 'contact_name', 'contact_title', 'address', 'city', 'region')
    list_display_links = ('company_name', 'contact_name')
    search_fields = ('company_name', 'contact_name')

 
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_id', 'product_name', 'supplier', 'category', 'discontinued')
    list_display_links = ('product_name',)               
    search_fields = ('product_name', 'supplier__company_name')  
    list_editable = ('discontinued',)                  

class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'customer', 'employee', 'order_date', 'required_date', 'shipped_date')
    list_display_links = ('order_id',)                  
    search_fields = ('customer__username', 'order_id')  

class OrderDetailAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'product', 'unit_price', 'quantity', 'discount')
    list_display_links = ('id',)                      
    search_fields = ('product__product_name', 'order__order_id')  
    list_editable = ('quantity', 'discount')          


admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderDetail, OrderDetailAdmin)
admin.site.register(Supplier, SupplierAdmin)