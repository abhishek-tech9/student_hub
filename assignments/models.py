from django.db import models
from django.contrib.auth.models import User


class Assignment(models.Model):
	title = models.CharField(max_length=200)
	description = models.TextField()
	posted_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assignments_posted')
	created_at = models.DateTimeField(auto_now_add=True)
	due_date = models.DateTimeField()
	is_completed = models.BooleanField(default=False)
	file = models.FileField(upload_to='assignments/', blank=True, null=True)

	def __str__(self):
		return self.title

class Bid(models.Model):
	assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='bids')
	bidder = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bids')
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	message = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	is_accepted = models.BooleanField(default=False)

	def __str__(self):
		return f"{self.bidder.username} - {self.amount}"

class AssignmentTransaction(models.Model):
	assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE)
	bid = models.ForeignKey(Bid, on_delete=models.CASCADE)
	paid_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions_made')
	paid_to = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions_received')
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	timestamp = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"{self.paid_by.username} paid {self.paid_to.username} for {self.assignment.title}"
