from django.shortcuts import render,get_object_or_404,redirect
from .models import Product,Category,Cart,CartItem,Variation
from django.core.paginator import EmptyPage,PageNotAnInteger,Paginator
from django.db.models import Q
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
        paginator = Paginator(product,6)
        page = request.GET.get('page')
        paged_product =paginator.get_page(page)
        product_count = product.count()
    else:
        product = Product.objects.all().filter(is_available=True).order_by('id')
        paginator = Paginator(product,3)
        page = request.GET.get('page')
        paged_product =paginator.get_page(page)
        product_count = product.count()
        
    context = {
        'product':paged_product,
        'product_count':product_count,
        'cat':cat,
        
    }
    return render(request,'store.html',context)

def detail(request,id):
    product = Product.objects.get(id=id)
    in_cart = CartItem.objects.filter(cart__cart_id=request.session.session_key,product=product).exists()
    
    context = {
        'product':product,
        'in_cart':in_cart,
    }
    return render(request,'product_detail.html',context)

def cart(request):
    cart = Cart.objects.get(cart_id=request.session.session_key)
    cart_item = CartItem.objects.filter(cart=cart, is_active=True)
    total = 0
    sub_total = 0
    
    for i in cart_item:
        i.sub_total = i.product.price * i.qty
        total += i.sub_total
        
    tax = (2*total)/100
    grand_total = tax+total
    
    
    context = {
        'cart_item':cart_item,
        'total':total,
        'sub_total':sub_total,
        'tax':tax,
        'grand_total':grand_total,
        
    }
    return render(request, 'cart.html', context)

def add_cart(request,id):
    product = Product.objects.get(id=id)
    product_variation = []
    if request.method == 'POST':
        for item in request.POST:
            key = item
            value = request.POST[key]
            
            try:
                variation = Variation.objects.get(product =product, variation_category__iexact = key,variation_value__iexact = value)
                product_variation.append(variation)
            except:
                pass
        
    
    if not request.session.session_key:
        request.session.create()
    try:
        cart = Cart.objects.get(cart_id = request.session.session_key)
    except Cart.DoesNotExist:
        cart = Cart.objects.create(
            cart_id = request.session.session_key
        )
        cart.save()
    is_cart_item_exists = CartItem.objects.filter(product=product,cart=cart).exists()
    if is_cart_item_exists:
        cart_item = CartItem.objects.filter(product=product,cart=cart)
        
        for i in cart_item:
            existing_variations = list(i.variations.all())
            if set(existing_variations) == set(product_variation):
                
                i.qty +=1
                i.save()
                return redirect('cart')
    
        cart_item = CartItem.objects.create(
            product =product,
            cart = cart,
            qty =1
        )
        if product_variation:
           cart_item.variations.add(*product_variation)
        cart_item.save()
    return redirect('cart')

def minus(request,id):
    #cart = Cart.objects.get(cart_id = request.session.session_key)
    #product = get_object_or_404(Product,id=id)
    #cart_item = CartItem.objects.get(cart=cart,product=product)
    cart_item = get_object_or_404(CartItem, id=id)
    if cart_item.qty > 1:
        cart_item.qty-=1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart')  

def remove(request,id):
    # cart = Cart.objects.get(cart_id = request.session.session_key)
    # product = get_object_or_404(Product,id=id)
    # cart_item = CartItem.objects.get(cart=cart,product=product)
    
    cart_item = get_object_or_404(CartItem, id=id)
    cart_item.delete()
    return redirect('cart')
    

def search(request):
    if 'keyword' in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            product = Product.objects.order_by('-created_date').filter(Q(description__icontains = keyword) | Q(name__icontains=keyword))
            product_count = product.count()
    context ={
        'product':product,
        'product_count':product_count
    }
    return render(request,'store.html',context)

