from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.contrib.auth.models import User
from .forms import UserRegisterForm, ProfileForm
from .models import Profile
from assignments.models import Assignment
from payments.models import Payment
from messaging.models import Message

class CustomLoginView(LoginView):
    def get_success_url(self):
        return '/profile/'

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    gigs = Assignment.objects.filter(posted_by=request.user).order_by('-created_at')[:5]
    payments_total = sum(float(p.amount) for p in Payment.objects.filter(payer=request.user)) if request.user else 0
    context = {
        'gigs_count': Assignment.objects.filter(posted_by=request.user).count(),
        'payments_total': f"{payments_total:,.0f}",
        'pending_count': Assignment.objects.filter(posted_by=request.user, is_completed=False).count(),
        'messages_count': Message.objects.filter(receiver=request.user, is_read=False).count(),
        'gigs': gigs,
        'user': request.user,
    }
    return render(request, 'dashboard_fixed.html', context)

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            Profile.objects.create(user=user)
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})

@login_required
def profile(request):
    profile = request.user.profile
    gigs_count = Assignment.objects.filter(posted_by=request.user).count()
    bids_count = Bid.objects.filter(bidder=request.user).count() if 'Bid' in globals() else 0
    earnings = sum(float(p.amount) for p in Payment.objects.filter(payee=request.user)) if request.user else 0
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'profile_fixed.html', {'form': form, 'profile': profile, 'gigs_count': gigs_count, 'bids_count': bids_count, 'earnings': f"{earnings:,.0f}" })
