from django.urls import path
from . import views

app_name = 'ats'

urlpatterns = [
    path('<int:pk>/scan/', views.ats_scan_api, name='scan_api'),
    path('<int:pk>/report/', views.ats_report_view, name='report'),
]
