from django.urls import path
from . import views

urlpatterns = [
    path('assign/<int:job_pk>/<int:user_pk>/', views.assign_assessment, name='assign_assessment'),
    path('submit/<int:assessment_id>/', views.submit_assessment, name='submit_assessment'),
    path('list/', views.assessment_list, name='assessment_list'),
    path('my-tests/', views.assessment_list, name='my_tests'),

]
