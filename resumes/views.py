import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import (
    Resume, PersonalInfo, WorkExperience, Education,
    SkillCategory, Skill, Project, Certification, CustomSection, CustomItem
)
from .forms import ResumeSettingsForm, PersonalInfoForm
from .sample_data import seed_sample_resume
from ats.scorer import calculate_ats_score


@login_required
def resume_create(request):
    load_sample = request.GET.get('sample', '0') == '1'
    if load_sample:
        resume = seed_sample_resume(request.user)
        messages.success(request, 'Sample resume loaded successfully!')
        return redirect('resumes:builder', pk=resume.pk)

    resume = Resume.objects.create(
        user=request.user,
        title='Untitled Resume',
        template='modern',
        color_scheme='blue',
        font_family='inter',
        spacing='normal',
    )
    PersonalInfo.objects.create(
        resume=resume,
        full_name=f"{request.user.first_name} {request.user.last_name}".strip() or request.user.username,
        email=request.user.email,
        phone=getattr(request.user.profile, 'phone', ''),
        job_title=getattr(request.user.profile, 'target_role', ''),
    )
    # Create default skill category
    SkillCategory.objects.create(resume=resume, name="Core Skills", order=1)

    messages.success(request, 'New resume created!')
    return redirect('resumes:builder', pk=resume.pk)


@login_required
def resume_builder(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    pi, _ = PersonalInfo.objects.get_or_create(resume=resume)

    if request.method == 'POST':
        action = request.POST.get('action', 'save_all')

        # Update Resume settings
        resume.title = request.POST.get('title', resume.title)
        resume.target_role = request.POST.get('target_role', resume.target_role)
        resume.template = request.POST.get('template', resume.template)
        resume.color_scheme = request.POST.get('color_scheme', resume.color_scheme)
        resume.font_family = request.POST.get('font_family', resume.font_family)
        resume.spacing = request.POST.get('spacing', resume.spacing)
        resume.is_public = 'is_public' in request.POST
        resume.save()

        # Update Personal Info
        pi.full_name = request.POST.get('full_name', pi.full_name)
        pi.job_title = request.POST.get('job_title', pi.job_title)
        pi.email = request.POST.get('email', pi.email)
        pi.phone = request.POST.get('phone', pi.phone)
        pi.location = request.POST.get('location', pi.location)
        pi.website = request.POST.get('website', pi.website)
        pi.linkedin = request.POST.get('linkedin', pi.linkedin)
        pi.github = request.POST.get('github', pi.github)
        pi.summary = request.POST.get('summary', pi.summary)
        pi.save()

        # Update Experiences
        for exp in resume.experiences.all():
            prefix = f'exp_{exp.id}_'
            if f'{prefix}company' in request.POST:
                exp.company = request.POST.get(f'{prefix}company', exp.company)
                exp.position = request.POST.get(f'{prefix}position', exp.position)
                exp.location = request.POST.get(f'{prefix}location', exp.location)
                exp.start_date = request.POST.get(f'{prefix}start_date', exp.start_date)
                exp.end_date = request.POST.get(f'{prefix}end_date', exp.end_date)
                exp.is_current = f'{prefix}is_current' in request.POST
                exp.description = request.POST.get(f'{prefix}description', exp.description)
                exp.save()

        # Update Educations
        for edu in resume.educations.all():
            prefix = f'edu_{edu.id}_'
            if f'{prefix}institution' in request.POST:
                edu.institution = request.POST.get(f'{prefix}institution', edu.institution)
                edu.degree = request.POST.get(f'{prefix}degree', edu.degree)
                edu.field_of_study = request.POST.get(f'{prefix}field_of_study', edu.field_of_study)
                edu.location = request.POST.get(f'{prefix}location', edu.location)
                edu.start_date = request.POST.get(f'{prefix}start_date', edu.start_date)
                edu.end_date = request.POST.get(f'{prefix}end_date', edu.end_date)
                edu.gpa = request.POST.get(f'{prefix}gpa', edu.gpa)
                edu.highlights = request.POST.get(f'{prefix}highlights', edu.highlights)
                edu.save()

        # Update Projects
        for proj in resume.projects.all():
            prefix = f'proj_{proj.id}_'
            if f'{prefix}title' in request.POST:
                proj.title = request.POST.get(f'{prefix}title', proj.title)
                proj.role = request.POST.get(f'{prefix}role', proj.role)
                proj.live_url = request.POST.get(f'{prefix}live_url', proj.live_url)
                proj.repo_url = request.POST.get(f'{prefix}repo_url', proj.repo_url)
                proj.technologies = request.POST.get(f'{prefix}technologies', proj.technologies)
                proj.description = request.POST.get(f'{prefix}description', proj.description)
                proj.save()

        # Update Certifications
        for cert in resume.certifications.all():
            prefix = f'cert_{cert.id}_'
            if f'{prefix}name' in request.POST:
                cert.name = request.POST.get(f'{prefix}name', cert.name)
                cert.issuer = request.POST.get(f'{prefix}issuer', cert.issuer)
                cert.issue_date = request.POST.get(f'{prefix}issue_date', cert.issue_date)
                cert.credential_id = request.POST.get(f'{prefix}credential_id', cert.credential_id)
                cert.credential_url = request.POST.get(f'{prefix}credential_url', cert.credential_url)
                cert.save()

        # Re-calculate ATS score
        calculate_ats_score(resume)

        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success', 'ats_score': resume.ats_score})

        messages.success(request, 'Resume updated successfully!')
        return redirect('resumes:builder', pk=resume.pk)

    # Initial ATS calculation if 0
    if resume.ats_score == 0:
        calculate_ats_score(resume)

    context = {
        'resume': resume,
        'pi': pi,
        'experiences': resume.experiences.all(),
        'educations': resume.educations.all(),
        'skill_categories': resume.skill_categories.prefetch_related('skills').all(),
        'projects': resume.projects.all(),
        'certifications': resume.certifications.all(),
        'custom_sections': resume.custom_sections.prefetch_related('items').all(),
        'settings_form': ResumeSettingsForm(instance=resume),
        'pi_form': PersonalInfoForm(instance=pi),
    }
    return render(request, 'resumes/builder.html', context)


@login_required
@require_POST
def add_item(request, pk, item_type):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)

    if item_type == 'experience':
        exp = WorkExperience.objects.create(
            resume=resume,
            company='Company Name',
            position='Job Position',
            start_date='Month Year',
            end_date='Present',
            is_current=True,
            description='Spearheaded key initiatives boosting team efficiency and delivering measurable business results.'
        )
    elif item_type == 'education':
        edu = Education.objects.create(
            resume=resume,
            institution='University / College',
            degree='Bachelor of Science',
            field_of_study='Computer Science',
            start_date='2020',
            end_date='2024'
        )
    elif item_type == 'project':
        proj = Project.objects.create(
            resume=resume,
            title='New Project',
            role='Creator / Developer',
            technologies='Python, Django, SQLite',
            description='Architected and built full-stack web application.'
        )
    elif item_type == 'skill_category':
        cat = SkillCategory.objects.create(
            resume=resume,
            name='Technical Skills'
        )
    elif item_type == 'skill':
        cat_id = request.POST.get('category_id')
        cat = get_object_or_404(SkillCategory, id=cat_id, resume=resume)
        name = request.POST.get('name', 'New Skill').strip()
        if name:
            Skill.objects.create(category=cat, name=name)
    elif item_type == 'certification':
        cert = Certification.objects.create(
            resume=resume,
            name='Certification Name',
            issuer='Issuing Organization',
            issue_date='2024'
        )
    elif item_type == 'custom_section':
        cs = CustomSection.objects.create(
            resume=resume,
            title='Awards & Honors'
        )
    elif item_type == 'custom_item':
        cs_id = request.POST.get('section_id')
        cs = get_object_or_404(CustomSection, id=cs_id, resume=resume)
        CustomItem.objects.create(section=cs, title='Title / Award Name', subtitle='Description')

    calculate_ats_score(resume)
    messages.success(request, f'Added new {item_type.replace("_", " ")} item!')
    return redirect('resumes:builder', pk=resume.pk)


@login_required
@require_POST
def delete_item(request, pk, item_type, item_id):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)

    if item_type == 'experience':
        WorkExperience.objects.filter(id=item_id, resume=resume).delete()
    elif item_type == 'education':
        Education.objects.filter(id=item_id, resume=resume).delete()
    elif item_type == 'project':
        Project.objects.filter(id=item_id, resume=resume).delete()
    elif item_type == 'skill_category':
        SkillCategory.objects.filter(id=item_id, resume=resume).delete()
    elif item_type == 'skill':
        Skill.objects.filter(id=item_id, category__resume=resume).delete()
    elif item_type == 'certification':
        Certification.objects.filter(id=item_id, resume=resume).delete()
    elif item_type == 'custom_section':
        CustomSection.objects.filter(id=item_id, resume=resume).delete()
    elif item_type == 'custom_item':
        CustomItem.objects.filter(id=item_id, section__resume=resume).delete()

    calculate_ats_score(resume)
    messages.info(request, 'Item removed.')
    return redirect('resumes:builder', pk=resume.pk)


@login_required
def resume_duplicate(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    new_resume = resume.duplicate()
    messages.success(request, f'Resume "{resume.title}" duplicated successfully!')
    return redirect('accounts:dashboard')


@login_required
def resume_delete(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    title = resume.title
    resume.delete()
    messages.info(request, f'Resume "{title}" was deleted.')
    return redirect('accounts:dashboard')


@login_required
def resume_preview(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    context = {'resume': resume}
    return render(request, 'resumes/preview.html', context)


@login_required
def resume_print(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    context = {'resume': resume, 'print_mode': True}
    return render(request, 'resumes/print.html', context)


def resume_public(request, slug):
    resume = get_object_or_404(Resume, share_slug=slug)
    if not resume.is_public and (not request.user.is_authenticated or request.user != resume.user):
        return render(request, 'resumes/private_notice.html', status=403)
    context = {'resume': resume}
    return render(request, 'resumes/public_view.html', context)
