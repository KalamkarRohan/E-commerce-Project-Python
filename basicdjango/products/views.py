from django.shortcuts import render
from django.http import HttpResponse
from .models import Products,Category
from .forms import Productform,extrafrom
from .forms import Register_form
from .models import Order,Products,Cart
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from  django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Count
from django.contrib.auth.decorators import login_required,permission_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import ProductSerializer
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import mixins,generics
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
# Create your views here.

# def create_product(request):
#   product = Products.objects.create(
    
#     name = "Tabel",
#     type = "TB"    
#   )
#   return HttpResponse("Product created")
  
def read_product(request):
  product = Products.objects.get(id=3)
  return render(request,'product_detail.html',{
    'product':product  
  })
  
def exclude_product(request):
  product = Products.objects.exclude(type='TB')
  return render(request,'product.html',{
    'products':product
  })
  
def price_by_product(request):
  product = Products.objects.order_by('-date')
  return render(request,'product.html',{
    'products':product
  })
  
def update_product(request):
  product = Products.objects.get(id=1)
  product.name = "Gaming Atharv"
  product.save()
  return render(request,'product.html',{
    'product':product
  })
  


# def products(request):  
#   product = Products.objects.all()
#   return render(request,'product.html',{
#     'products':product
#   })
  
@login_required(login_url='login/')
def products(request):
    product = Products.objects.prefetch_related('tags')
    categories = Category.objects.all()
    paginator = Paginator(product,2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    

    return render(request, 'product.html', {
        'products': page_obj,
        'categories': categories
    })

@login_required(login_url='login/')
def create_product(request):
  if not request.user.has_perm('products.add_products'):
        return HttpResponse("You don't have permission to add products.")
  if request.method == "POST":
    form = Productform(request.POST)
    if form.is_valid():
      name = form.cleaned_data['name']
    
      
      
      Products.objects.create(
        name = name,
      
        
      
      )
      product = Products.objects.all
      return render(request,'product.html',
                    {
                      'products':product
                    })

      
  else:
    form = Productform()
    
  return render(
    request,
    'product_form.html',
    {'form':form}
  )
        

def extra(request):
  if request.method  == "POST":
    form = extrafrom(request.POST)
    if form.is_valid():
      name = form.cleaned_data['name']
      Products.objects.create(
        name = name,

      )
      product = Products.objects.all
      return render(request,'product.html',
                    {
                      'products':product
                    })
  else:
    form = extrafrom()
  return render( request,'product_form.html',{
    'form':form
  })

def Register(request):
  if request.method == "POST":
    form = Register_form(request.POST)
    if form.is_valid():
      name = form.cleaned_data['name'] 
      user_name = form.cleaned_data['user_name']
      password = form.cleaned_data['password']
      
      User.objects.create_user(
        username= user_name,
        password= password,
        first_name = name,
    
      )
      return HttpResponse("Added successfully ")
  else:
    form = Register_form()
  return render(request,"register.html",
                {'form':form  })
  
def login_user(request):
  if request.method == "POST":
    username = request.POST.get("username")
    password = request.POST.get("password")
    
    user = authenticate(request,username = username ,password = password)
    if user is not None:
      login(request,user)
      return redirect(products)
    
    else:
      return render (request,"login.html",{
        "error": "Invalid username or password"
      })
  return render(request,"login.html") 


@login_required(login_url='login/')
def create_order(request,product_id): 
  product = get_object_or_404(Products,id = product_id)
  Order.objects.create(
    user = request.user,
    product = product
    )
  return redirect('my_orders')
  
@login_required(login_url='login/')     
def my_order(request):
  order = Order.objects.filter(user =request.user)
  return render(request,'orders.html',
                {
                  'orders':order
                })
  
@login_required(login_url='login/')
@require_POST
def cancel_order(request,order_id):
  order = get_object_or_404(
    Order,
    id = order_id,
    user = request.user
  )
  
  if request.method == "POST":
    order.status = 'canceled'
    order.save()
  return redirect('my_orders')

@login_required(login_url='login/')
def add_to_cart(request,product_id):
  product = get_object_or_404(Products,id = product_id)
  cart = Cart.objects.filter(user = request.user,product = product).first()
  quantity = int(request.POST.get('quantity', 1))
  if request.method == "POST":
    if cart:
      cart.quantity+= quantity
      cart.save()
    else:
      Cart.objects.create(
        user = request.user,
        product = product,
        quantity = quantity
      )
      
    return redirect('my_cart')
  return redirect('products')

@login_required(login_url='login/')
def update_cart(request,cart_id):
  cart = get_object_or_404( 
                           Cart,
                           id = cart_id,
                           user = request.user
                           )
  if request.method=="POST":
    quantity = int(request.POST.get('quantity',1))
    if quantity >=1:
      cart.quantity = quantity
      cart.save()
  return redirect('my_cart')



@login_required(login_url='login/')
def my_cart(request):
    carts = Cart.objects.filter(user=request.user)

    return render(request, 'cart.html', {
        'carts': carts
    })
    
@login_required(login_url='login/')
def remove_from_cart(request,cart_id):
  cart = get_object_or_404(
    Cart,
    user = request.user,
    id = cart_id
  )
  if request.method=="POST":
    cart.delete() 
  return redirect('my_cart')

@login_required(login_url='login/')
def total_cart(request,cart_id):
  cart_item =Cart.objects.filter(user= request.user )
  total = 0
  for i in cart_item:
    subtotoal = i.product.price * i.quantity
    total+=subtotoal
    
  return render(request,'cart.html',{
    'cart':cart_item,
    'total':total
  })  
    

# @login_required(login_url='login/')
# def search(request):
#   search = request.GET.get('search','')
#   product = Products.objects.filter(name__icontains = search)
#   paginator = Paginator(product,2)
#   page_number = request.GET.get('page')
#   page_obj = paginator.get_page(page_number)
#   categories = Category.objects.all()

  
#   return render(request,'product.html',
#                  {
#                    'products':page_obj,
#                    'categories': categories,
#                    'search_query':search,  
                   
#                  })

@login_required(login_url='login/')
def search(request):
    search_query = request.GET.get('search', '')

    product = Products.objects.filter(
        name__icontains=search_query
    )

    paginator = Paginator(product, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    return render(request, 'product.html', {
        'products': page_obj,
        'categories': categories,
        'search_query': search_query,
    })  
    
  
    

@login_required(login_url='login/')
def categories(request,category_id):
  product = Products.objects.filter(category__name = category_id)
  
  return render(request,'product.html',{
    'products':product
  })

@login_required(login_url='login/')
def categories(request, category_id):
    product = Products.objects.filter(category_id=category_id)
    categories_list = Category.objects.all()

    return render(request, 'product.html', {
        'products': product,
        'categories': categories_list
    })


def user_cart_count(request):
    user = User.objects.annotate(
      cart_count = Count('cart')
    )
    return render (request,'user_cart_count.html',{
      'users':user
    })
    
@login_required
def order_details(request,id):
  order = get_object_or_404(
      Order,
      user = request.user,
      id = id
  )
  return render(request,'order_detail.html',
                {
                  'order':order
                })
  




      
@ api_view(['GET','PUT','PATCH','DELETE'])
def product_filter(request,pk):
  product = get_object_or_404(Products,pk=pk)  
  if request.method == "GET":
    serialize = ProductSerializer(product)
    return Response(serialize.data)
  
  elif request.method  == "PUT":
    product = get_object_or_404(Products, pk=pk)
    serializer = ProductSerializer(product,data = request.data)
    if serializer.is_valid():
      serializer.save()
      return Response(serializer.data,status=status.HTTP_200_OK)
   
    else:
      return Response(
              serializer.errors,
              status= status.HTTP_400_BAD_REQUEST 
            )

  elif request.method == "DELETE":
    product.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
  
  elif request.method == "PATCH":
    product = get_object_or_404(Products,pk = pk)
    serializer = ProductSerializer(product, data = request.data, partial = True)
    if serializer.is_valid():
      serializer.save()
      return Response(serializer.data)
    else:
      return Response(
        serializer.errors,
          status=status.HTTP_400_BAD_REQUEST
          )
    
# class Prodcut_class(APIView):
#   def get(self,request):
#     product = Products.objects.all()
#     serializer = ProductSerializer(product,many= True)
#     return Response(serializer.data)
  
#   def post(self,request):
#     serializer = ProductSerializer(data = request.data)
#     if serializer.is_valid():
#       serializer.save()
#       return Response(serializer.data)
#     else:
#       return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

# class Product_detail(APIView):
#   def get(self,request,id):
#     product = get_object_or_404(Products,id= id)
#     serializer = ProductSerializer(product)
#     return Response(serializer.data)
    
#   def put(self, request, id):
#     product = get_object_or_404(Products, id=id)

#     serializer = ProductSerializer(
#         product,
#         data=request.data
#     )

#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)

#     return Response(
#         serializer.errors,
#         status=status.HTTP_400_BAD_REQUEST
#     )

  
class Product_class(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
  queryset = Products.objects.all()
  serializer_class = ProductSerializer
    
  def get (self,request):
    return self.list(request)
  
  def post (self,request):
    return self.create(request)
  
def Product_detail():
  pass
def Product_detail():
  pass
def Product_filter():
  pass

class Product_detail(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView):
  
  queryset = Products.objects.all()
  serializer_class = ProductSerializer
  
  def get (self,request,pk):
    return self.retrieve(request,pk)
  
  def put(self,request,pk):
    return self.update(request,pk)
  
class ProductViewSet(ModelViewSet):
  queryset = Products.objects.all()
  serializer_class = ProductSerializer
  serializer.save(user=self.request.user)
  filterset_fields = ['category']
  search_fields =  ['name']
  permission_classes = [IsAuthenticatedOrReadOnly]
