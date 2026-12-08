from django.test import TestCase
from .models import Products

class Producttestcase(TestCase):
  def test_product(self):
    product = Products.objects.create(name = "Laptop")
  
    
    self.assertEqual(product.name,"Laptop")
    
class ProductViewTest(TestCase):
    def test_product_page(self):
        response = self.client.get('/products/')
        self.assertEqual(response.status_code, 200)