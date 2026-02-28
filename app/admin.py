from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Category ,Account,Product,Cart,CartItem,Variation

# Register your models here.
class Category_(admin.ModelAdmin):
    prepopulated_fields= {'slug':('name',)}
    list_display =['name','slug','image']

admin.site.register(Category,Category_)

class Account_(UserAdmin):
    list_display =['email','first_name','last_name','username','last_login','date_joined','is_active']
    list_display_links = ['email','first_name','last_name']
    readonly_fields =('last_login','date_joined')
    ordering = ('-date_joined',)
    filter_horizontal =()
    list_filter = ()
    fieldsets = ()
admin.site.register(Account,Account_)

class Proudct_(admin.ModelAdmin):
    list_display =['name','price','stock','category','created_date','is_available']
    prepopulated_fields = {'slug':('name',)}
admin.site.register(Product,Proudct_)

class Cart_(admin.ModelAdmin):
    list_display =['cart_id','date_added']
admin.site.register(Cart,Cart_)

class CartItem_(admin.ModelAdmin):
    list_display =['product','cart','qty','is_active']
admin.site.register(CartItem,CartItem_)

class Variation_(admin.ModelAdmin):
    list_display = ['product','variation_category','variation_value','is_active','created_date']
    list_editable =['is_active',]
    list_filter = ['product','variation_category','variation_value',]
admin.site.register(Variation,Variation_)