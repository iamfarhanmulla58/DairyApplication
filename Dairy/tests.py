from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import MilkCollectionRecord


class MilkCollectionTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_milk_record_creates_total_bill_with_shift_and_buffalo(self):
        response = self.client.post(reverse('home'), {
            'farmer_id': 'F-1001',
            'farmer_name': 'Ravi Patel',
            'animal_type': 'Buffalo',
            'shift': 'Morning',
            'collection_date': '2026-08-18',
            'milk_liters': '50',
            'fat': '4.5',
            'snf': '8.2',
            'rate_per_liter': '48.50',
        })

        self.assertEqual(response.status_code, 302)
        record = MilkCollectionRecord.objects.get(farmer_id='F-1001', shift='Morning')
        self.assertEqual(record.total_bill, Decimal('2425.00'))
        self.assertEqual(record.animal_type, 'Buffalo')
