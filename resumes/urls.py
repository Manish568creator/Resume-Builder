from django.urls import path
from . import views

app_name = 'resumes'

urlpatterns = [
    path('create/', views.resume_create, name='create'),
    path('<int:pk>/builder/', views.resume_builder, name='builder'),
    path('<int:pk>/preview/', views.resume_preview, name='preview'),
    path('<int:pk>/print/', views.resume_print, name='print'),
    path('<int:pk>/duplicate/', views.resume_duplicate, name='duplicate'),
    path('<int:pk>/delete/', views.resume_delete, name='delete'),
    path('<int:pk>/add/<str:item_type>/', views.add_item, name='add_item'),
    path('<int:pk>/delete/<str:item_type>/<int:item_id>/', views.delete_item, name='delete_item'),
    path('share/<slug:slug>/', views.resume_public, name='public_view'),
]
