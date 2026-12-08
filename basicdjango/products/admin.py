from django.contrib import admin
from .models import Products,Category,Profile,Tag


# Register your models here.
admin.site.register(Products)
admin.site.register(Category)
admin.site.register(Profile)
admin.site.register(Tag)