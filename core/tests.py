from django.test import TestCase
from .models import Customer, Estimate

class BasicModelTests(TestCase):
    def test_customer_creation(self):
        c = Customer.objects.create(name='Test', email='t@example.com')
        self.assertEqual(str(c), 'Test')

    def test_estimate_creation(self):
        c = Customer.objects.create(name='Test2', email='t2@example.com')
        e = Estimate.objects.create(customer=c, summary='Work', amount=1000.00)
        self.assertIn('Test2', str(e))
