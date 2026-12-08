from django.test import TestCase
from rest_framework import status
from rest_framework import reverse
from rest_framework.test import APITestCase

# Create your tests here.


# class ProductAPITest(APITestCase):

#     def test_get_products(self):
#         url = "/products/api/products/viewset/"

#         response = self.client.get(url)

#         self.assertEqual(
#             response.status_code,
#             status.HTTP_200_OK
#         )

def test_get_products(self):
    url = "/products/api/products/viewset/"

    response = self.client.get(url, follow=False)

    print("Status:", response.status_code)
    print("Redirect URL:", response.get("Location"))

    self.assertEqual(response.status_code, 200)