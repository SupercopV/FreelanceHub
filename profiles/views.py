from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import ProfileEditForm, UserEditForm
from django.contrib.auth import get_user_model

User = get_user_model()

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
def edit_profile(request):
    return redirect('profile_edit')
