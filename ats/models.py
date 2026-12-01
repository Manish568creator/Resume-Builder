from django.db import models
from resumes.models import Resume


class ATSScanHistory(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='ats_scans')
    job_title = models.CharField(max_length=180, blank=True, default='')
    job_company = models.CharField(max_length=180, blank=True, default='')
    job_description = models.TextField(blank=True, default='')
    overall_score = models.PositiveSmallIntegerField(default=0)
    matched_keywords = models.JSONField(default=list, blank=True)
    missing_keywords = models.JSONField(default=list, blank=True)
    score_breakdown = models.JSONField(default=dict, blank=True)
    recommendations = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'ATS Scan {self.overall_score}% for {self.resume.title} ({self.job_title})'
