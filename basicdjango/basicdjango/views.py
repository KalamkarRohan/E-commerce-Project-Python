from django.http import HttpResponse
from django.shortcuts import render


def home(request):
      products = [
        {"name": "Laptop", "price": 55000},
        {"name": "Mouse", "price": 1200},
        {"name": "Keyboard", "price": 2500}
    ]
      return render(request,"home.html",{
      "products":products})

def about(request):
  return HttpResponse("Hello ROhan this is about")

def rohan(request):
    user = {
    "name": "rohan",
    "age": 23,
    "active": True
  }
    return render(request,"rohan.html",{ 
                "user":user }) 
