from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from decimal import Decimal


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_addition(self):
        calc = Calculation(num1=5, num2=3, operator='+')
        calc.save()
        self.assertEqual(calc.result, Decimal('8.00000'))
        self.assertIsNone(calc.error)

    def test_subtraction(self):
        calc = Calculation(num1=10, num2=4, operator='-')
        calc.save()
        self.assertEqual(calc.result, Decimal('6.00000'))
        self.assertIsNone(calc.error)

    def test_multiplication(self):
        calc = Calculation(num1=7, num2=8, operator='*')
        calc.save()
        self.assertEqual(calc.result, Decimal('56.00000'))
        self.assertIsNone(calc.error)

    def test_division(self):
        calc = Calculation(num1=15, num2=3, operator='/')
        calc.save()
        self.assertEqual(calc.result, Decimal('5.00000'))
        self.assertIsNone(calc.error)

    def test_division_by_zero(self):
        calc = Calculation(num1=10, num2=0, operator='/')
        calc.save()
        self.assertIsNone(calc.result)
        self.assertEqual(calc.error, "Error: Divide by Zero")

    def test_decimal_addition(self):
        calc = Calculation(num1=Decimal('2.5'), num2=Decimal('3.7'), operator='+')
        calc.save()
        self.assertEqual(calc.result, Decimal('6.20000'))
        self.assertIsNone(calc.error)

    def test_large_number_calculation(self):
        calc = Calculation(num1=999999, num2=1, operator='+')
        calc.save()
        self.assertEqual(calc.result, Decimal('1000000.00000'))
        self.assertIsNone(calc.error)

    def test_overflow_handling(self):
        calc = Calculation(num1=Decimal('9999999999'), num2=1, operator='+')
        calc.save()
        self.assertIsNone(calc.result)
        self.assertEqual(calc.error, "Overflow")

    def test_negative_number_handling(self):
        calc = Calculation(num1=Decimal('-5'), num2=3, operator='+')
        calc.save()
        self.assertEqual(calc.result, Decimal('-2.00000'))
        self.assertIsNone(calc.error)

    def test_string_representation(self):
        calc = Calculation(num1=5, num2=3, operator='+', result=8)
        self.assertEqual(str(calc), "5.00000 + 3.00000 = 8.00000")

        calc2 = Calculation(num1=10, num2=0, operator='/', error="Error: Divide by Zero")
        self.assertEqual(str(calc2), "10.00000 / 0.00000 = Error: Divide by Zero")

        calc3 = Calculation(num1=2, num2=2, operator='+')
        self.assertEqual(str(calc3), "2.00000 + 2.00000 = Pending")