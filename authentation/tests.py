

from django.test import TestCase
from django.urls import reverse

# Create your tests here.
class BasicTest(TestCase):
    def test_home_page_status_code(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
