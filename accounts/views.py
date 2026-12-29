
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .forms import UserRegistrationForm
from .models import UserProfile
from athlete.models import AthleteProfile
from coach.models import CoachProfile


def home_view(request):
    return render(request, 'home.html')


def about_view(request):
    return render(request, 'about.html')


def contact_view(request):
    return render(request, 'contact.html')


def public_coaches_view(request):

    coaches = CoachProfile.objects.filter(
        is_approved=True
    ).select_related(
        'user_profile__user'
    ).order_by('-created_at')

    return render(
        request,
        'public_coaches.html',
        {'coaches': coaches}
    )


def register_view(request):

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            profile = UserProfile.objects.create(
                user=user,
                role=form.cleaned_data['role'],
                phone=form.cleaned_data['phone'],
                date_of_birth=form.cleaned_data['date_of_birth'],
                gender=form.cleaned_data['gender'],
                address=form.cleaned_data['address']
            )

            if profile.role == 'ATHLETE':
                AthleteProfile.objects.create(
                    user_profile=profile
                )

            elif profile.role == 'COACH':
                CoachProfile.objects.create(
                    user_profile=profile,
                    specialization='General Fitness'
                )

            messages.success(
                request,
                'Registration successful. Please login.'
            )

            return redirect('login')

    else:
        form = UserRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if user.is_superuser:
                return redirect('admin:index')

            try:
                profile = user.profile

                if profile.role == 'ATHLETE':
                    return redirect('athlete_dashboard')

                elif profile.role == 'COACH':
                    return redirect('coach_dashboard')

            except UserProfile.DoesNotExist:
                pass

            return redirect('home')

        else:
            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'accounts/login.html')


@login_required
def logout_view(request):

    logout(request)

    messages.success(
        request,
        'You have been logged out successfully.'
    )

    return redirect('login')
