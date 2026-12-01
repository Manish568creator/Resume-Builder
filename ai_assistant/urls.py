from django.urls import path
from . import views

app_name = 'ai_assistant'

urlpatterns = [
    path('generate-summary/', views.generate_summary_api, name='generate_summary'),
    path('enhance-bullet/', views.enhance_bullet_api, name='enhance_bullet'),
    path('suggest-skills/', views.suggest_skills_api, name='suggest_skills'),
]
