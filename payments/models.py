from django.db import models
from django.contrib.auth.models import User

class Payment(models.Model):
	payer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments_made')
	payee = models.ForeignKey(User, on_delete=models.CASCADE, related_name='payments_received')
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	timestamp = models.DateTimeField(auto_now_add=True)
	status = models.CharField(max_length=20, default='pending')  # e.g., pending, completed

	def __str__(self):
		return f"{self.payer.username} paid {self.payee.username} {self.amount} ({self.status})"
