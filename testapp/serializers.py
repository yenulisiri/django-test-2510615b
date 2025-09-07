from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation
from decimal import Decimal


class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operator', 'result', 'error']

    def validate(self, data):
        num1 = data.get('num1')
        num2 = data.get('num2')
        operator = data.get('operator')

        if not all([num1, num2, operator]):
            raise serializers.ValidationError("Must provide num1, num2 and operator")

        return data