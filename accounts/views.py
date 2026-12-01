from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import UserRegisterForm, UserProfileForm
from resumes.models import Resume


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            profile = user.profile
            profile.phone = form.cleaned_data.get('phone', '')
            profile.target_role = form.cleaned_data.get('target_role', '')
            profile.save()

            # Create default sample resume for new user
            from resumes.sample_data import seed_sample_resume
            seed_sample_resume(user)

            login(request, user)
            messages.success(request, f'Welcome to ResumeCraft AI, {user.first_name or user.username}! A starter resume has been created for you.')
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password. Please try again.')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been safely logged out.')
    return redirect('login')


@login_required
def dashboard_view(request):
    resumes = request.user.resumes.all()
    total_resumes = resumes.count()
    avg_ats = int(sum(r.ats_score for r in resumes) / total_resumes) if total_resumes > 0 else 0
    context = {
        'resumes': resumes,
        'total_resumes': total_resumes,
        'avg_ats': avg_ats,
    }
    return render(request, 'accounts/dashboard.html', context)


@login_required
def profile_view(request):
    user = request.user
    profile = user.profile
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            user.first_name = form.cleaned_data.get('first_name', user.first_name)
            user.last_name = form.cleaned_data.get('last_name', user.last_name)
            user.email = form.cleaned_data.get('email', user.email)
            user.save()
            form.save()
            messages.success(request, 'Profile and API settings updated successfully!')
            return redirect('profile')
    else:
        initial = {
            'first_name': user.first_name,
            'last_name': user.last_name,
            'email': user.email,
        }
        form = UserProfileForm(instance=profile, initial=initial)
    return render(request, 'accounts/profile.html', {'form': form})
