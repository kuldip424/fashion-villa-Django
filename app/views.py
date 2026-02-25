from django.shortcuts import render,get_object_or_404
from .models import Product,Category
# Create your views here.
def home(request):
    cat = Category.objects.all()
    product = Product.objects.all().filter(is_available=True)
    context ={
        'product':product,
        'cat':cat,
    }
    return render(request,'home.html', context)

def store(request,id=None):
    cat = Category.objects.all()
    if id:
        product = Product.objects.filter(category=id,is_available=True)
        product_count = product.count()
    else:
        product = Product.objects.all().filter(is_available=True)
        product_count = product.count()
        
    context = {
        'product':product,
        'product_count':product_count,
        'cat':cat,
        
    }
    return render(request,'store.html',context)

def detail(request,id):
    product = Product.objects.get(id=id)
    context = {
        'product':product
    }
    return render(request,'product_detail.html',context)
