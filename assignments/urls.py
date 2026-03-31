from django.urls import path
from . import views

urlpatterns = [
    path('gigs/', views.gigs_list, name='gigs_list'),
    path('post_gig/', views.post_gig, name='post_gig'),
    path('pay_and_assign/<int:gig_id>/', views.pay_and_assign, name='pay_and_assign'),
]
