from django.contrib import admin
from .models import Assignment, Bid, AssignmentTransaction

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
	list_display = ('title', 'posted_by', 'created_at', 'due_date', 'is_completed')

@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
	list_display = ('assignment', 'bidder', 'amount', 'created_at', 'is_accepted')

@admin.register(AssignmentTransaction)
class AssignmentTransactionAdmin(admin.ModelAdmin):
	list_display = ('assignment', 'bid', 'paid_by', 'paid_to', 'amount', 'timestamp')
