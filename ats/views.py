import json
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from resumes.models import Resume
from .models import ATSScanHistory
from .scorer import calculate_ats_score


@login_required
@require_POST
def ats_scan_api(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    job_description = request.POST.get('job_description', '')
    job_title = request.POST.get('job_title', '')
    job_company = request.POST.get('job_company', '')

    result = calculate_ats_score(resume, job_description=job_description)

    # Record history
    scan = ATSScanHistory.objects.create(
        resume=resume,
        job_title=job_title or resume.target_role or 'General ATS Audit',
        job_company=job_company,
        job_description=job_description,
        overall_score=result['overall_score'],
        matched_keywords=result['matched_keywords'],
        missing_keywords=result['missing_keywords'],
        score_breakdown=result['breakdown'],
        recommendations=result['recommendations']
    )

    return JsonResponse({
        'status': 'success',
        'overall_score': result['overall_score'],
        'job_match_score': result.get('job_match_score'),
        'breakdown': result['breakdown'],
        'matched_keywords': result['matched_keywords'],
        'missing_keywords': result['missing_keywords'],
        'recommendations': result['recommendations'],
        'scan_id': scan.id
    })


@login_required
def ats_report_view(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    result = calculate_ats_score(resume)
    recent_scans = resume.ats_scans.all()[:10]
    context = {
        'resume': resume,
        'ats_result': result,
        'recent_scans': recent_scans,
    }
    return render(request, 'ats/report.html', context)
