from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal
import json


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)  # Authenticate the client

    def test_get_calculation_list(self):
        Calculation.objects.create(num1=5, num2=3, operator='+')
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['num1'], '5.00000')

    def test_get_calculation_detail(self):
        calculation = Calculation.objects.create(num1=5, num2=3, operator='+')
        url = reverse('calculation-detail', args=[calculation.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], '5.00000')

    def test_get_calculation_detail_not_found(self):
        url = reverse('calculation-detail', args=[999])  # Non-existent PK
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_post_calculation(self):
        url = reverse('calculation-list')
        data = {'num1': 5, 'num2': 3, 'operator': '+'}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        self.assertEqual(Calculation.objects.first().result, Decimal('8.00000'))

    def test_post_calculation_invalid_data(self):
        url = reverse('calculation-list')
        data = {'num1': 5, 'num2': 3}  # Missing operator
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_put_calculation(self):
        calculation = Calculation.objects.create(num1=5, num2=3, operator='+')
        url = reverse('calculation-detail', args=[calculation.pk])
        data = {'num1': 10, 'num2': 2, 'operator': '-'}
        response = self.client.put(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db()
        self.assertEqual(calculation.num1, Decimal('10.00000'))
        self.assertEqual(calculation.result, Decimal('8.00000'))

    def test_put_calculation_not_found(self):
        url = reverse('calculation-detail', args=[999])
        data = {'num1': 10, 'num2': 2, 'operator': '-'}
        response = self.client.put(url, data)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_delete_calculation(self):
        calculation = Calculation.objects.create(num1=5, num2=3, operator='+')
        url = reverse('calculation-detail', args=[calculation.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_delete_calculation_not_found(self):
        url = reverse('calculation-detail', args=[999])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)