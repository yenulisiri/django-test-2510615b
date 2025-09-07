from django.db import models
from django.contrib.auth.models import User


class Calculation(models.Model):
    num1 = models.DecimalField(max_digits=15, decimal_places=5)
    num2 = models.DecimalField(max_digits=15, decimal_places=5)
    operator = models.CharField(max_length=1, choices=[('+', '+'), ('-', '-'), ('*', '*'), ('/', '/')])
    result = models.DecimalField(max_digits=15, decimal_places=5, blank=True, null=True)
    error = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.num1} {self.operator} {self.num2} = {self.result or self.error or 'Pending'}"

    def save(self, *args, **kwargs):
        try:
            if self.operator == '/' and self.num2 == 0:
                self.result = None
                self.error = "Error: Divide by Zero"
            else:
                if self.operator == '+':
                    self.result = self.num1 + self.num2
                elif self.operator == '-':
                    self.result = self.num1 - self.num2
                elif self.operator == '*':
                    self.result = self.num1 * self.num2
                elif self.operator == '/':
                    self.result = self.num1 / self.num2
                if self.result is not None and abs(self.result) > 9999999999:  # Check for overflow, assuming 10 digits
                    self.result = None
                    self.error = "Overflow"

        except Exception as e:
            self.result = None
            self.error = str(e)

        super().save(*args, **kwargs)