from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from . import ai_engine


@login_required
@require_POST
def generate_summary_api(request):
    role = request.POST.get('role', '')
    skills = request.POST.get('skills', '')
    api_key = getattr(request.user.profile, 'gemini_api_key', None)

    summary = ai_engine.generate_summary(role=role, skills=skills, api_key=api_key)
    return JsonResponse({'status': 'success', 'summary': summary})


@login_required
@require_POST
def enhance_bullet_api(request):
    bullet = request.POST.get('bullet', '')
    role = request.POST.get('role', '')
    api_key = getattr(request.user.profile, 'gemini_api_key', None)

    enhanced = ai_engine.enhance_bullet_point(bullet_text=bullet, role=role, api_key=api_key)
    return JsonResponse({'status': 'success', 'enhanced': enhanced})


@login_required
@require_POST
def suggest_skills_api(request):
    role = request.POST.get('role', '')
    api_key = getattr(request.user.profile, 'gemini_api_key', None)

    skills = ai_engine.suggest_skills_for_role(role=role, api_key=api_key)
    return JsonResponse({'status': 'success', 'skills': skills})
