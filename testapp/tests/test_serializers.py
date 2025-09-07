from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer
from decimal import Decimal


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {'num1': Decimal('5.0'), 'num2': Decimal('3.0'), 'operator': '+'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_serializer_invalid_data_missing_fields(self):
        data = {'num1': Decimal('5.0'), 'num2': Decimal('3.0')}  # Missing operator
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_serializer_create(self):
        data = {'num1': Decimal('5.0'), 'num2': Decimal('3.0'), 'operator': '+'}
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)  # Ensure it's valid before saving
        calculation = serializer.save()
        self.assertEqual(calculation.num1, Decimal('5.0'))
        self.assertEqual(calculation.num2, Decimal('3.0'))
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, Decimal('8.0'))

    def test_serializer_update(self):
        calculation = Calculation.objects.create(num1=Decimal('5.0'), num2=Decimal('3.0'), operator='+')

        updated_data = {'num1': Decimal('10.0'), 'num2': Decimal('2.0'), 'operator': '-'}
        serializer = CalculationSerializer(calculation, data=updated_data)

        if serializer.is_valid():
            serializer.save()

            calculation.refresh_from_db()

            self.assertEqual(calculation.num1, Decimal('10.0'))
            self.assertEqual(calculation.num2, Decimal('2.0'))
            self.assertEqual(calculation.operator, '-')
            self.assertEqual(calculation.result, Decimal('8.0'))
        else:
            self.fail("Serializer should be valid.")