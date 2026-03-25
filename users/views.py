from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import User, FreelancerProfile, RecruiterProfile

def profile_view(request, username):
    viewed_user = get_object_or_404(User, username=username)
    if viewed_user.role == 'FREELANCER':
        profile = getattr(viewed_user, 'freelancer_profile', None)
    else:
        profile = getattr(viewed_user, 'recruiter_profile', None)
        
    context = {
        'profile_user': viewed_user,
        'profile': profile
    }
    return render(request, 'profiles/profile_view.html', context)

@login_required
def profile_edit(request):
    user = request.user
    if user.role == 'FREELANCER':
        profile, _ = FreelancerProfile.objects.get_or_create(user=user)
    else:
        profile, _ = RecruiterProfile.objects.get_or_create(user=user)
    
    if request.method == 'POST':
        # User core fields
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name = request.POST.get('last_name', user.last_name)
        user.email = request.POST.get('email', user.email)
        user.phone_number = request.POST.get('phone_number', user.phone_number)
        
        if 'profile_picture' in request.FILES:
            user.profile_picture = request.FILES['profile_picture']
            
        user.save()
        
        # Profile specific fields
        bio = request.POST.get('bio', '')
        if user.role == 'FREELANCER':
            profile.bio = bio
            profile.skills = request.POST.get('skills', '')
        else:
            profile.company_bio = bio
            profile.company_name = request.POST.get('company_name', '')
            profile.website = request.POST.get('website', profile.website)
            
        profile.save()
        return redirect('profile', username=user.username)
        
    context = {
        'profile': profile,
        'user': user,
        'user_form': user,  # passing user as form placeholder for template
        'profile_form': profile # passing profile as form placeholder for template
    }
    return render(request, 'profiles/edit_profile.html', context)

@login_required
def portfolio_view(request):
    if request.user.role != 'FREELANCER':
        return redirect('dashboard')
    items = request.user.portfolio_items.all()
    return render(request, 'users/portfolio.html', {'items': items})
