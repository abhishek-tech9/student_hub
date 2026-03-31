from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView
from django.contrib.auth.models import User
from .forms import UserRegisterForm, ProfileForm
from .models import Profile, FileUpload
from assignments.models import Assignment, Bid
from payments.models import Payment
from assignments.messaging.models import Message

class CustomLoginView(LoginView):
    def get_success_url(self):
        return '/profile/'

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    gigs = Assignment.objects.filter(posted_by=request.user).order_by('-created_at')[:5]
    payments_total = sum(float(p.amount) for p in Payment.objects.filter(payer=request.user)) if request.user else 0
    recent_uploads = FileUpload.objects.filter(user=request.user).order_by('-uploaded_at')[:5]
    all_recent_uploads = FileUpload.objects.order_by('-uploaded_at')[:5]
    students = Profile.objects.select_related('user').order_by('-created_at')[:8]
    unread_count = Message.objects.filter(receiver=request.user, is_read=False).count()
    context = {
        'gigs_count': Assignment.objects.filter(posted_by=request.user).count(),
        'payments_total': f"{payments_total:,.0f}",
        'pending_count': Assignment.objects.filter(posted_by=request.user, is_completed=False).count(),
        'messages_count': unread_count,
        'recent_uploads': recent_uploads,
        'recent_uploads_count': recent_uploads.count(),
        'all_recent_uploads': all_recent_uploads,
        'gigs': gigs,
        'user': request.user,
        'students': students,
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
    profile_obj, created = Profile.objects.get_or_create(user=request.user)
    gigs_count = Assignment.objects.filter(posted_by=request.user).count()
    bids_count = Bid.objects.filter(bidder=request.user).count()
    earnings = sum(float(p.amount) for p in Payment.objects.filter(payee=request.user)) if request.user else 0
    uploads = FileUpload.objects.filter(user=request.user).order_by('-uploaded_at')[:12]
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile_obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = ProfileForm(instance=profile_obj)
    context = {
        'form': form,
        'profile': profile_obj,
        'gigs_count': gigs_count,
        'bids_count': bids_count,
        'earnings': f"{earnings:,.0f}",
        'uploads': uploads,
    }
    return render(request, 'profile_fixed.html', context)

@login_required
def student_profile(request, username):
    other_user = get_object_or_404(User, username=username)
    if other_user == request.user:
        return redirect('profile')
    profile = get_object_or_404(Profile, user=other_user)
    gigs_count = Assignment.objects.filter(posted_by=other_user).count()
    earnings = sum(float(p.amount) for p in Payment.objects.filter(payee=other_user)) or 0
    uploads = FileUpload.objects.filter(user=other_user).order_by('-uploaded_at')[:12]
    
    if request.method == 'POST':
        if 'send_message' in request.POST:
            content = request.POST.get('message_content')
            if content:
                Message.objects.create(
                    sender=request.user,
                    receiver=other_user,
                    content=content
                )
                messages.success(request, 'Message sent successfully!')
        elif 'make_payment' in request.POST:
            amount = request.POST.get('payment_amount')
            if amount:
                Payment.objects.create(
                    payer=request.user,
                    payee=other_user,
                    amount=float(amount)
                )
                messages.success(request, f'Payment of ₹{amount} sent!')
        return redirect('student_profile', username=username)
    
    context = {
        'other_user': other_user,
        'profile': profile,
        'gigs_count': gigs_count,
        'earnings': f"₹{earnings:,.0f}",
        'uploads': uploads,
    }
    return render(request, 'student_profile.html', context)

@login_required
def messages_list(request):
    received_messages = Message.objects.filter(receiver=request.user).order_by('-timestamp')
    sent_messages = Message.objects.filter(sender=request.user).order_by('-timestamp')
    unread_count = Message.objects.filter(receiver=request.user, is_read=False).count()
    # Mark unread as read
    Message.objects.filter(receiver=request.user, is_read=False).update(is_read=True)
    context = {
        'received_messages': received_messages,
        'sent_messages': sent_messages,
        'unread_count': unread_count,
    }
    return render(request, 'messages.html', context)

@login_required
def upload_files(request):
    uploads = FileUpload.objects.filter(user=request.user).order_by('-uploaded_at')[:10]
    if request.method == 'POST':
        title = request.POST.get('title', 'Untitled upload')
        uploaded_count = 0
        for uploaded_file in request.FILES.getlist('files'):
            FileUpload.objects.create(
                user=request.user,
                title=title,
                file=uploaded_file
            )
            uploaded_count += 1
        messages.success(request, f'{uploaded_count} files uploaded successfully!')
        return redirect('upload_files')
    return render(request, 'upload.html', {'uploads': uploads})
