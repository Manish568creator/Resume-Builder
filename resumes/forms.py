from django import forms
from .models import (
    Resume, PersonalInfo, WorkExperience, Education,
    SkillCategory, Skill, Project, Certification, CustomSection, CustomItem
)

INPUT_CLASSES = 'w-full px-3.5 py-2 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition text-sm'
SELECT_CLASSES = 'w-full px-3.5 py-2 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition text-sm bg-white'
TEXTAREA_CLASSES = 'w-full px-3.5 py-2 rounded-lg border border-slate-300 focus:ring-2 focus:ring-blue-500 focus:outline-none transition text-sm'


class ResumeSettingsForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['title', 'target_role', 'template', 'color_scheme', 'font_family', 'spacing', 'is_public']
        widgets = {
            'title': forms.TextInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'e.g. Senior Software Engineer Resume'}),
            'target_role': forms.TextInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'e.g. Full Stack Developer'}),
            'template': forms.Select(attrs={'class': SELECT_CLASSES}),
            'color_scheme': forms.Select(attrs={'class': SELECT_CLASSES}),
            'font_family': forms.Select(attrs={'class': SELECT_CLASSES}),
            'spacing': forms.Select(attrs={'class': SELECT_CLASSES}),
            'is_public': forms.CheckboxInput(attrs={'class': 'w-4 h-4 text-blue-600 rounded focus:ring-blue-500'}),
        }


class PersonalInfoForm(forms.ModelForm):
    class Meta:
        model = PersonalInfo
        fields = ['full_name', 'job_title', 'email', 'phone', 'location', 'website', 'linkedin', 'github', 'summary']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'John Doe'}),
            'job_title': forms.TextInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'Senior Software Engineer'}),
            'email': forms.EmailInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'john.doe@example.com'}),
            'phone': forms.TextInput(attrs={'class': INPUT_CLASSES, 'placeholder': '+1 (555) 123-4567'}),
            'location': forms.TextInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'San Francisco, CA'}),
            'website': forms.URLInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'https://johndoe.dev'}),
            'linkedin': forms.URLInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'https://linkedin.com/in/johndoe'}),
            'github': forms.URLInput(attrs={'class': INPUT_CLASSES, 'placeholder': 'https://github.com/johndoe'}),
            'summary': forms.Textarea(attrs={'class': TEXTAREA_CLASSES, 'rows': 4, 'placeholder': 'High-impact 3-4 sentence elevator pitch...'}),
        }
