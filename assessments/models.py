from django.db import models
from django.conf import settings
from jobs.models import Job

class Assessment(models.Model):
    STATUS_CHOICES = (
        ('ASSIGNED', 'Assigned'),
        ('SUBMITTED', 'Submitted'),
        ('REVIEWED', 'Reviewed'),
    )
    
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    recruiter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='assigned_assessments')
    freelancer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='freelancer_assessments')
    title = models.CharField(max_length=255)
    description = models.TextField()
    deadline = models.DateTimeField()
    attachment = models.FileField(upload_to='assessment_attachments/', blank=True, null=True)
    submission_link = models.URLField(blank=True, null=True)
    submission_file = models.FileField(upload_to='assessments/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ASSIGNED')
    score = models.IntegerField(blank=True, null=True)
    feedback = models.TextField(blank=True)

    def __str__(self):
        return self.title
