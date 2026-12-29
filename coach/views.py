
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from accounts.models import UserProfile
from .models import WorkoutSchedule
from athlete.models import AthleteProfile, FitnessRecord


@login_required
def coach_dashboard(request):

    try:
        user_profile = UserProfile.objects.get(
            user=request.user,
            role='COACH'
        )

    except UserProfile.DoesNotExist:
        messages.error(request, 'Coach access only.')
        return redirect('home')

    coach = user_profile.coach_details

    context = {
        'user_profile': user_profile,
        'coach': coach,
    }

    return render(
        request,
        'coach/dashboard.html',
        context
    )


@login_required
def workout_schedule_view(request):

    try:
        user_profile = UserProfile.objects.get(
            user=request.user,
            role='COACH'
        )
        coach = user_profile.coach_details

    except UserProfile.DoesNotExist:
        messages.error(request, 'Coach access only.')
        return redirect('home')

    athletes = AthleteProfile.objects.all()

    if request.method == 'POST':

        athlete_id = request.POST.get('athlete')
        workout_name = request.POST.get('workout_name')
        description = request.POST.get('description')
        workout_date = request.POST.get('workout_date')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')

        athlete = AthleteProfile.objects.get(id=athlete_id)

        WorkoutSchedule.objects.create(
            coach=coach,
            athlete=athlete,
            workout_name=workout_name,
            description=description,
            workout_date=workout_date,
            start_time=start_time,
            end_time=end_time
        )

        messages.success(
            request,
            'Workout schedule created successfully.'
        )

        return redirect('workout_schedule')

    schedules = WorkoutSchedule.objects.filter(
        coach=coach
    ).select_related('athlete__user_profile__user')

    context = {
        'athletes': athletes,
        'schedules': schedules,
    }

    return render(
        request,
        'coach/workout_schedule.html',
        context
    )


@login_required
def athlete_progress_view(request):

    try:
        user_profile = UserProfile.objects.get(
            user=request.user,
            role='COACH'
        )

    except UserProfile.DoesNotExist:
        messages.error(request, 'Coach access only.')
        return redirect('home')

    coach = user_profile.coach_details

    athletes = AthleteProfile.objects.filter(
        workout_schedules__coach=coach
    ).select_related(
        'user_profile__user'
    ).distinct()

    selected_athlete = None
    records = FitnessRecord.objects.none()

    athlete_id = request.GET.get('athlete')

    if athlete_id:

        selected_athlete = athletes.filter(
            id=athlete_id
        ).first()

        if selected_athlete:

            records = FitnessRecord.objects.filter(
                athlete=selected_athlete
            ).order_by(
                '-record_date',
                '-created_at'
            )

    context = {
        'athletes': athletes,
        'selected_athlete': selected_athlete,
        'records': records,
    }

    return render(
        request,
        'coach/athlete_progress.html',
        context
    )
