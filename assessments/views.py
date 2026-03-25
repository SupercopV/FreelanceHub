from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Assessment
from jobs.models import Job

@login_required
def assign_assessment(request, job_pk, user_pk):
    if request.user.role != 'RECRUITER':
        return redirect('dashboard')
    
    job = get_object_or_404(Job, pk=job_pk, recruiter=request.user)
    freelancer = get_object_or_404(request.user.__class__, pk=user_pk)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        deadline = request.POST.get('deadline')
        attachment = request.FILES.get('attachment')
        
        Assessment.objects.create(
            job=job,
            recruiter=request.user,
            freelancer=freelancer,
            title=title,
            description=description,
            deadline=deadline,
            attachment=attachment
        )
        return redirect('assessment_list')
        
    return render(request, 'assessments/assign_form.html', {'job': job, 'freelancer': freelancer})

@login_required
def assessment_list(request):
    if request.user.role == 'RECRUITER':
        assessments = request.user.assigned_assessments.all().order_by('-deadline')
    else:
        assessments = request.user.freelancer_assessments.all().order_by('-deadline')
    return render(request, 'assessments/assessment_list.html', {'assessments': assessments})

@login_required
def submit_assessment(request, assessment_id):
    if request.user.role != 'FREELANCER':
        return redirect('dashboard')
        
    assessment = get_object_or_404(Assessment, id=assessment_id, freelancer=request.user)
    
    if request.method == 'POST':
        submission_link = request.POST.get('submission_link')
        if submission_link:
            assessment.submission_link = submission_link
            assessment.status = 'SUBMITTED'
            assessment.save()
            return redirect('my_tests')
            
    return render(request, 'assessments/submit_form.html', {'assessment': assessment})
