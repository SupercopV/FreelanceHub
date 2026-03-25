from django.urls import path
from . import views

urlpatterns = [
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('portfolio/', views.portfolio_view, name='portfolio'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
]
