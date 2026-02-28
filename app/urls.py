from django.urls import path 
from . import views
urlpatterns = [
    path('',views.home, name='home'),
    path('store/',views.store,name='store'),
    path('category/<int:id>/',views.store,name='category'),
    path('detail/<int:id>/',views.detail,name='detail'),
    path('cart/',views.cart,name='cart'),
    path('add_cart/<int:id>/',views.add_cart,name='add_cart'),
    path('remove/<int:id>',views.remove,name='remove'),
    path('minus/<int:id>/',views.minus,name='minus'),
    path('search/',views.search,name='search'),
]
