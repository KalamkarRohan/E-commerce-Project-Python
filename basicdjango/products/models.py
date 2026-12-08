from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django import forms
# Create your models here.


class Tag(models.Model):
  name = models.CharField(max_length=100)
  
  
class Category(models.Model):
  name = models.CharField(max_length=100)
  def __str__(self):
        return self.name
class Products(models.Model):
  name = models.CharField(max_length=100)
  image = models.ImageField(upload_to='product_img/')
  date = models.DateTimeField(default=timezone.now)
  tags = models.ManyToManyField(Tag)
    
  category = models.ForeignKey (
    Category,
    on_delete=models.CASCADE,
    related_name="products",
    null=True,
    blank=True
    
  )
  user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="products",
        null=True,
        blank=True
    )
  def __str__(self):
        return self.name


  
class Profile(models.Model):
  user = models.OneToOneField(
    User,
    on_delete=models.CASCADE
  )
  phone = models.CharField(max_length=100)
  address = models.CharField(max_length=100)

  
  def __str__(self):
    return self.user.username
  
class Order(models.Model):
  status = [
    ('ordered','Ordered'),
    ('cancelled','Cancelded'),
  ]
  user = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    related_name='order'
  )
  product = models.ForeignKey(
    Products,
    on_delete= models.CASCADE
  )
  
  status  = models.CharField(
    max_length=20,
    choices=status,
    default='ordered'
  )
  def __str__(self):
        return f"{self.user.username} - {self.product.name}"


class Cart(models.Model):
  user = models.ForeignKey(
    User,on_delete=models.CASCADE
  )
  
  product = models.ForeignKey(
    Products,
    on_delete=models.CASCADE
  )
    
  quantity = models.IntegerField(
    default=1
  )