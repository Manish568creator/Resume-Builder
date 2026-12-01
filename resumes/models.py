import uuid
from django.db import models
from django.contrib.auth.models import User


class Resume(models.Model):
    TEMPLATE_CHOICES = [
        ('modern', 'Modern Clean'),
        ('minimalist', 'Minimalist ATS Pro'),
        ('executive', 'Executive Standard'),
        ('tech', 'Tech & Developer'),
        ('creative', 'Modern Creative'),
    ]

    COLOR_CHOICES = [
        ('blue', 'Sapphire Blue'),
        ('indigo', 'Royal Indigo'),
        ('emerald', 'Emerald Green'),
        ('slate', 'Slate Monochrome'),
        ('violet', 'Deep Violet'),
        ('amber', 'Warm Amber'),
    ]

    FONT_CHOICES = [
        ('inter', 'Inter Sans'),
        ('merriweather', 'Merriweather Serif'),
        ('playfair', 'Playfair Display'),
        ('mono', 'JetBrains Mono'),
        ('outfit', 'Outfit Modern'),
    ]

    SPACING_CHOICES = [
        ('compact', 'Compact'),
        ('normal', 'Normal'),
        ('spacious', 'Spacious'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='resumes')
    title = models.CharField(max_length=200, default='My Professional Resume')
    target_role = models.CharField(max_length=150, blank=True, default='')
    template = models.CharField(max_length=30, choices=TEMPLATE_CHOICES, default='modern')
    color_scheme = models.CharField(max_length=30, choices=COLOR_CHOICES, default='blue')
    font_family = models.CharField(max_length=30, choices=FONT_CHOICES, default='inter')
    spacing = models.CharField(max_length=20, choices=SPACING_CHOICES, default='normal')
    is_public = models.BooleanField(default=False)
    share_slug = models.SlugField(max_length=64, unique=True, default=uuid.uuid4)
    ats_score = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated_at']

    def __str__(self):
        return f'{self.title} ({self.user.username})'

    def duplicate(self):
        new_resume = Resume.objects.create(
            user=self.user,
            title=f'{self.title} (Copy)',
            target_role=self.target_role,
            template=self.template,
            color_scheme=self.color_scheme,
            font_family=self.font_family,
            spacing=self.spacing,
            is_public=False,
            ats_score=self.ats_score,
        )

        if hasattr(self, 'personal_info'):
            pi = self.personal_info
            PersonalInfo.objects.create(
                resume=new_resume,
                full_name=pi.full_name,
                job_title=pi.job_title,
                email=pi.email,
                phone=pi.phone,
                location=pi.location,
                website=pi.website,
                linkedin=pi.linkedin,
                github=pi.github,
                summary=pi.summary,
            )

        for exp in self.experiences.all():
            WorkExperience.objects.create(
                resume=new_resume,
                company=exp.company,
                position=exp.position,
                location=exp.location,
                start_date=exp.start_date,
                end_date=exp.end_date,
                is_current=exp.is_current,
                description=exp.description,
                order=exp.order,
            )

        for edu in self.educations.all():
            Education.objects.create(
                resume=new_resume,
                institution=edu.institution,
                degree=edu.degree,
                field_of_study=edu.field_of_study,
                location=edu.location,
                start_date=edu.start_date,
                end_date=edu.end_date,
                is_current=edu.is_current,
                gpa=edu.gpa,
                highlights=edu.highlights,
                order=edu.order,
            )

        for cat in self.skill_categories.all():
            new_cat = SkillCategory.objects.create(
                resume=new_resume,
                name=cat.name,
                order=cat.order,
            )
            for sk in cat.skills.all():
                Skill.objects.create(
                    category=new_cat,
                    name=sk.name,
                    level=sk.level,
                    order=sk.order,
                )

        for proj in self.projects.all():
            Project.objects.create(
                resume=new_resume,
                title=proj.title,
                role=proj.role,
                live_url=proj.live_url,
                repo_url=proj.repo_url,
                technologies=proj.technologies,
                description=proj.description,
                order=proj.order,
            )

        for cert in self.certifications.all():
            Certification.objects.create(
                resume=new_resume,
                name=cert.name,
                issuer=cert.issuer,
                issue_date=cert.issue_date,
                expiry_date=cert.expiry_date,
                credential_id=cert.credential_id,
                credential_url=cert.credential_url,
                order=cert.order,
            )

        for cs in self.custom_sections.all():
            new_cs = CustomSection.objects.create(
                resume=new_resume,
                title=cs.title,
                order=cs.order,
            )
            for item in cs.items.all():
                CustomItem.objects.create(
                    section=new_cs,
                    title=item.title,
                    subtitle=item.subtitle,
                    date=item.date,
                    description=item.description,
                    order=item.order,
                )

        return new_resume


class PersonalInfo(models.Model):
    resume = models.OneToOneField(Resume, on_delete=models.CASCADE, related_name='personal_info')
    full_name = models.CharField(max_length=150, blank=True, default='')
    job_title = models.CharField(max_length=150, blank=True, default='')
    email = models.EmailField(blank=True, default='')
    phone = models.CharField(max_length=40, blank=True, default='')
    location = models.CharField(max_length=150, blank=True, default='')
    website = models.CharField(max_length=200, blank=True, default='')
    linkedin = models.CharField(max_length=200, blank=True, default='')
    github = models.CharField(max_length=200, blank=True, default='')
    summary = models.TextField(blank=True, default='')

    def __str__(self):
        return f'{self.full_name} ({self.resume.title})'


class WorkExperience(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='experiences')
    company = models.CharField(max_length=150)
    position = models.CharField(max_length=150)
    location = models.CharField(max_length=120, blank=True, default='')
    start_date = models.CharField(max_length=50, blank=True, default='')
    end_date = models.CharField(max_length=50, blank=True, default='')
    is_current = models.BooleanField(default=False)
    description = models.TextField(blank=True, default='')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def bullets_list(self):
        if not self.description:
            return []
        lines = [line.strip().lstrip('•-* ').strip() for line in self.description.splitlines() if line.strip()]
        return lines

    def __str__(self):
        return f'{self.position} at {self.company}'


class Education(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='educations')
    institution = models.CharField(max_length=180)
    degree = models.CharField(max_length=150)
    field_of_study = models.CharField(max_length=150, blank=True, default='')
    location = models.CharField(max_length=120, blank=True, default='')
    start_date = models.CharField(max_length=50, blank=True, default='')
    end_date = models.CharField(max_length=50, blank=True, default='')
    is_current = models.BooleanField(default=False)
    gpa = models.CharField(max_length=20, blank=True, default='')
    highlights = models.TextField(blank=True, default='')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def highlights_list(self):
        if not self.highlights:
            return []
        return [line.strip().lstrip('•-* ').strip() for line in self.highlights.splitlines() if line.strip()]

    def __str__(self):
        return f'{self.degree} - {self.institution}'


class SkillCategory(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='skill_categories')
    name = models.CharField(max_length=100, default='Technical Skills')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.name} ({self.resume.title})'


class Skill(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=80)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='intermediate')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.name


class Project(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=150)
    role = models.CharField(max_length=100, blank=True, default='')
    live_url = models.CharField(max_length=255, blank=True, default='')
    repo_url = models.CharField(max_length=255, blank=True, default='')
    technologies = models.CharField(max_length=255, blank=True, default='')
    description = models.TextField(blank=True, default='')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def tech_list(self):
        if not self.technologies:
            return []
        return [t.strip() for t in self.technologies.split(',') if t.strip()]

    def bullets_list(self):
        if not self.description:
            return []
        return [line.strip().lstrip('•-* ').strip() for line in self.description.splitlines() if line.strip()]

    def __str__(self):
        return self.title


class Certification(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='certifications')
    name = models.CharField(max_length=150)
    issuer = models.CharField(max_length=150)
    issue_date = models.CharField(max_length=50, blank=True, default='')
    expiry_date = models.CharField(max_length=50, blank=True, default='')
    credential_id = models.CharField(max_length=100, blank=True, default='')
    credential_url = models.CharField(max_length=255, blank=True, default='')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def __str__(self):
        return f'{self.name} - {self.issuer}'


class CustomSection(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='custom_sections')
    title = models.CharField(max_length=100, default='Honors & Awards')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.title} ({self.resume.title})'


class CustomItem(models.Model):
    section = models.ForeignKey(CustomSection, on_delete=models.CASCADE, related_name='items')
    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=150, blank=True, default='')
    date = models.CharField(max_length=50, blank=True, default='')
    description = models.TextField(blank=True, default='')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title
