from django import forms
from . models import Products
from django.contrib.auth.models import User

class Productform(forms.Form):
  name = forms.CharField(max_length=100)
  type = forms.CharField(max_length=100)
  
  def clean_name(self):
    name = self.cleaned_data['name']
    if len(name)<3:
      raise forms.ValidationError(
        'Product must have atleat 3 words '
      )
    return name

class extrafrom(forms.ModelForm):
  class Meta:
    model = Products
    fields =  ['name']
    
class Register_form(forms.Form):
  name = forms.CharField(max_length=100, required=True)
  last_name = forms.CharField(max_length=100,required=False)
  user_name = forms.CharField(max_length=100, required=True)
  password = forms.CharField(max_length=100,required=True)
  
  def clean_user_name(self):
    user_name = self.cleaned_data['user_name']
    if User.objects.filter(username=user_name).exists():
      raise forms.ValidationError(
        "This username is already taken."
        )
    return user_name
  
