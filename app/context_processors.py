from .models import Cart,CartItem
def counter(request):
    if 'admin' in request.path:
        return {}
    else:
        try:
            cart = Cart.objects.get(cart_id = request.session.session_key)
            cart_item = CartItem.objects.filter(cart=cart,is_active=True)
            cart_count=0
            for i in cart_item:
                cart_count += i.qty
        except Cart.DoesNotExist:
            cart_item = 0
    return dict(cart_count=cart_count)