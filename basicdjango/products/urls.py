from django.urls import path,include
from . import views
from .views import product_filter,Product_class,Product_detail
from .views import ProductViewSet
from rest_framework.routers import DefaultRouter





router = DefaultRouter()
router.register('api/products/viewset',ProductViewSet,basename='product')



urlpatterns = [
    path('',views.products,name="products"),
    path('create/', views.create_product,  name="create_product"),
    path('',include(router.urls)),
    path('read/',views.read_product,name="Read_product",),
    path('exclude/',views.exclude_product, name="exclude_product"),
    path('price/',views.price_by_product, name="price_by_product"),
    path('update/',views.update_product, name="update_product"),
    path('cp/',views.create_product,name='create_product'),
    path ('ex/',views.extra,name='extraform'),
    path ('register/',views.Register,name='register'),
    path('login/',views.login_user,name="login"),
    path('my-orders/',views.my_order,name='my_orders'),
    path('create-order/<int:product_id>/', views.create_order, name='create_order'),
    path('cancel-order/<int:order_id>/', views.cancel_order, name='cancel_order'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('my-cart/', views.my_cart, name='my_cart'),
    path('update/<int:cart_id>/',views.update_cart,name='update_cart'),
    path('delete/<int:cart_id>/',views.remove_from_cart,name='remove_from_cart'),
    path('total/',views.total_cart,name='total_cart'),
    path('search/',views.search,name='search'),
    path('catrgory/',views.categories,name='category'),
    path('category/<int:category_id>/', views.categories, name='categories'),
    path('count/',views.user_cart_count,name='user_cart_count'),
    path('order_detail/<int:id>/',views.order_details,name='order_detail'),
    path('api/products/<int:pk>/', product_filter, name='product_api'), 
    path('api/products/class/',Product_class.as_view(),name = 'product_class'),
    path('api/products/class/<int:pk>/',Product_detail.as_view(),name='product_detail'),
   

  

] 