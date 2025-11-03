from django.shortcuts import get_object_or_404, redirect
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Category, Supplier, Product, Order, OrderDetail
from .forms import CategoryForm, SupplierForm, ProductForm, OrderForm, OrderDetailForm
from django.views.generic import TemplateView

# def index(request):
#     context = {
#         'category': Category.objects.all(),
#         'supplier': Supplier.objects.all(),
#         'product': Product.objects.all(),
#         'order': Order.objects.all(),
#         'order_detail': OrderDetail.objects.all(),
#     }
#     return render(request, 'index.html', context)



# def add_news1(request):
#     if request.method == 'POST':
#         form = CategoryForm(request.POST, request.FILES)
#         if form.is_valid():
#             Category.objects.create(**form.cleaned_data)
#             return redirect('home')
#     else:
#         form = CategoryForm()
    
#     return render(request, 'Category_add_news.html', {'form': form})


# def add_news2(request):
#     if request.method == 'POST':
#         form = SupplierForm(request.POST, request.FILES)
#         if form.is_valid():
#             Supplier.objects.create(**form.cleaned_data)
#             return redirect('home')
#     else:
#         form = SupplierForm()

#     return render(request, 'Supplier_add_news.html', {'form': form})



# def add_news3(request):
#     if request.method == 'POST':
#         form = ProductForm(request.POST, request.FILES)
#         if form.is_valid():
#             Product.objects.create(**form.cleaned_data)
#             return redirect('home')
#     else:
#         form = ProductForm()

#     return render(request, 'Product_add_news.html', {'form': form})



# def add_news4(request):
#     if request.method == 'POST':
#         form = OrderForm(request.POST, request.FILES)
#         if form.is_valid():
#             Order.objects.create(**form.cleaned_data)
#             return redirect('home')
#     else:
#         form = OrderForm()

#     return render(request, 'Order_add_news.html', {'form': form})



# def add_news5(request):
#     if request.method == 'POST':
#         form = OrderDetailForm(request.POST, request.FILES)
#         if form.is_valid():
#             OrderDetail.objects.create(**form.cleaned_data)
#             return redirect('home')
#     else:
#         form = OrderDetailForm()

#     return render(request, 'OrderDetail_add_news.html', {'form': form})



# def category(request):
#     cate = Category.objects.all()
#     return render(request, 'Category.html', {'category': cate})

# def supplier(request):
#     sup = Supplier.objects.all()
#     return render(request, 'Supplier.html', {'supplier': sup})

# def product(request):
#     pro = Product.objects.all()
#     return render(request, 'Product.html', {'product': pro})

# def order(request):
#     ord = Order.objects.all()
#     return render(request, 'Order.html', {'order': ord})

# def orderDetail(request):
#     orde = OrderDetail.objects.all()
#     return render(request, 'OrderDetail.html', {'order_detail': orde})


# def delete_order_detail(request , id):
#     d = OrderDetail.objects.get(id = id)
#     d.delete()
#     return redirect('orderDetail')

# def delete_order(request , id):
#     o = Order.objects.get(order_id = id)
#     o.delete()
#     return redirect('order')

# def delete_product(request , id):
#     p = Product.objects.get(product_id = id)
#     p.delete()
#     return redirect('product')

# def delete_category(request , id):
#     c = Category.objects.get(category_id = id)
#     c.delete()
#     return redirect('category')

# def delete_supplier(request , id):
#     s = Supplier.objects.get(supplier_id = id)
#     s.delete()
#     return redirect('supplier')


# def Category_update_new(request , pk):
#     new = get_object_or_404(Category , category_id = pk)
#     if request.method == 'POST':
#         form = CategoryForm(request.POST , instance = new)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     else:
#         form = CategoryForm(instance = new)
#     context = {
#         'form' : form,
#         'new' : new
#     }

#     return render(request , 'Category_update_new.html' , context=context)

# def Order_update_new(request , pk):
#     new = get_object_or_404(Order , order_id = pk)
#     if request.method == 'POST':
#         form = OrderForm(request.POST , instance = new)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     else:
#         form = OrderForm(instance = new)

#     context = {
#         'form' : form,
#         'new' : new
#     }
#     return render(request , 'Order_update_new.html' , context=context)

# def OrderDetail_update_new(request , pk):
#     new = get_object_or_404(OrderDetail , id = pk)
#     if request.method == 'POST':
#         form = OrderDetailForm(request.POST , instance = new)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     else:
#         form = OrderDetailForm(instance = new)

#     context = {
#         'form' : form,
#         'new' : new
#     }

#     return render(request , 'OrderDetail_update_new.html' , context=context)


# def Product_update_new(request , pk):
#     new = get_object_or_404(Product , product_id = pk)
#     if request.method == 'POST':
#         form = ProductForm(request.POST , instance = new)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     else:
#         form = ProductForm(instance = new)
#     context = {
#         'form' : form,
#         'new' : new
#     }

#     return render(request , 'Product_update_new.html' , context = context)

# def Supplier_update_new(request , pk):
#     new = get_object_or_404(Supplier ,supplier_id = pk)
#     if request.method == 'POST':
#         form = SupplierForm(request.POST , instance = new)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#     else:
#         form = SupplierForm(instance = new)
#     context = {
#         'form' : form,
#         'new' : new
#     }

#     return render(request , 'Supplier_update_new.html' , context=context)



class CategoryListView(ListView):
    model = Category
    template_name = 'Category.html'
    context_object_name = 'category'

class SupplierListView(ListView):
    model = Supplier
    template_name = 'Supplier.html'
    context_object_name = 'supplier'

class ProductListView(ListView):
    model = Product
    template_name = 'Product.html'
    context_object_name = 'product'

class OrderListView(ListView):
    model = Order
    template_name = 'Order.html'
    context_object_name = 'order'

class OrderDetailListView(ListView):
    model = OrderDetail
    template_name = 'OrderDetail.html'
    context_object_name = 'order_detail'

class CategoryCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'Category_add_news.html'
    success_url = reverse_lazy('home')

class SupplierCreateView(CreateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'Supplier_add_news.html'
    success_url = reverse_lazy('home')

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'Product_add_news.html'
    success_url = reverse_lazy('home')

class OrderCreateView(CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'Order_add_news.html'
    success_url = reverse_lazy('home')

class OrderDetailCreateView(CreateView):
    model = OrderDetail
    form_class = OrderDetailForm
    template_name = 'OrderDetail_add_news.html'
    success_url = reverse_lazy('home')


class CategoryUpdateView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'Category_update_new.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('home')

class SupplierUpdateView(UpdateView):
    model = Supplier
    form_class = SupplierForm
    template_name = 'Supplier_update_new.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('home')

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'Product_update_new.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('home')

class OrderUpdateView(UpdateView):
    model = Order
    form_class = OrderForm
    template_name = 'Order_update_new.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('home')

class OrderDetailUpdateView(UpdateView):
    model = OrderDetail
    form_class = OrderDetailForm
    template_name = 'OrderDetail_update_new.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('home')


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'Category.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('category')

class SupplierDeleteView(DeleteView):
    model = Supplier
    template_name = 'Supplier.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('supplier')

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'Product.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('product')

class OrderDeleteView(DeleteView):
    model = Order
    template_name = 'Order.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('order')

class OrderDetailDeleteView(DeleteView):
    model = OrderDetail
    template_name = 'OrderDetail.html'
    pk_url_kwarg = 'pk'
    success_url = reverse_lazy('orderDetail')



class HomeView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = Category.objects.all()
        context['supplier'] = Supplier.objects.all()
        context['product'] = Product.objects.all()
        context['order'] = Order.objects.all()
        context['order_detail'] = OrderDetail.objects.all()
        return context