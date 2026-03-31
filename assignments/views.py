from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Assignment

@login_required
def gigs_list(request):
    gigs = Assignment.objects.filter(posted_by=request.user).order_by('-created_at')[:10]
    context = {'gigs': gigs}
    return render(request, 'gigs_list.html', context)

@login_required
def post_gig(request):
    if request.method == 'POST':
        assignment = Assignment.objects.create(
            title=request.POST['title'],
            description=request.POST['description'],
            posted_by=request.user,
            due_date=request.POST.get('due_date', ''),
        )
        messages.success(request, 'Gig posted successfully!')
        return redirect('gigs_list')
    return render(request, 'post_gig.html')

@login_required
def pay_and_assign(request, gig_id):
    gig = get_object_or_404(Assignment, id=gig_id, posted_by=request.user)
    # Stub for payment - create transaction etc.
    messages.success(request, f'Assigned gig {gig.title}!')
    return redirect('gigs_list')
