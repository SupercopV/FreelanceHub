from django import forms
from allauth.account.forms import SignupForm
from .models import FreelancerProfile, RecruiterProfile

class CustomSignupForm(SignupForm):
    ROLE_CHOICES = (
        ('FREELANCER', 'Freelancer'),
        ('RECRUITER', 'Recruiter'),
    )
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.RadioSelect)
    
    def save(self, request):
        user = super(CustomSignupForm, self).save(request)
        user.role = self.cleaned_data['role']
        user.save()
        
        if user.role == 'FREELANCER':
            FreelancerProfile.objects.get_or_create(user=user)
        else:
            RecruiterProfile.objects.get_or_create(user=user)
            
        return user
