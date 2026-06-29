from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Menu, Booking
from .serializers import MenuSerializer

class MenuTest(TestCase):
    def test_get_item(self):
        item = Menu.objects.create(name="IceCream", price=80, menu_item_description="Cold and sweet")
        self.assertEqual(str(item), "IceCream")

class MenuViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        # Create a test user for DRF API authentication
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.client.force_authenticate(user=self.user)
        # Create test Menu items
        self.item1 = Menu.objects.create(name="Salad", price=5, menu_item_description="Healthy greens")
        self.item2 = Menu.objects.create(name="Pizza", price=12, menu_item_description="Delicious cheese")

    def test_getall(self):
        # Fetch menu items using the DRF endpoint
        response = self.client.get('/api/menu/')
        # Retrieve all items from database and serialize
        menus = Menu.objects.all()
        serializer = MenuSerializer(menus, many=True)
        # Assert status code and structure correctness
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)
