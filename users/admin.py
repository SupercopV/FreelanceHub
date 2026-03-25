from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, FreelancerProfile, RecruiterProfile

class FreelancerProfileInline(admin.StackedInline):
    model = FreelancerProfile
    can_delete = False

class RecruiterProfileInline(admin.StackedInline):
    model = RecruiterProfile
    can_delete = False

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('Role Information', {'fields': ('role', 'phone_number', 'profile_picture')}),
    )
    inlines = [FreelancerProfileInline, RecruiterProfileInline]

admin.site.register(User, CustomUserAdmin)
