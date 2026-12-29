
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from accounts.models import UserProfile
from admin_panel.models import TrainingProgram, FitnessClass
from coach.models import WorkoutSchedule
from .models import FitnessClassBooking, FitnessRecord


@login_required
def athlete_dashboard(request):

    try:
        user_profile = UserProfile.objects.get(
            user=request.user,
            role='ATHLETE'
        )
    except UserProfile.DoesNotExist:
        messages.error(request, 'Athlete access only.')
        return redirect('home')

    athlete = user_profile.athlete_details

    context = {
        'user_profile': user_profile,
        'athlete': athlete,
    }

    return render(
        request,
        'athlete/dashboard.html',
        context
    )


@login_required
def training_programs_view(request):

    try:
        UserProfile.objects.get(
            user=request.user,
            role='ATHLETE'
        )
    except UserProfile.DoesNotExist:
        messages.error(request, 'Athlete access only.')
        return redirect('home')

    programs = TrainingProgram.objects.filter(
        is_active=True
    ).order_by('-created_at')

    return render(
        request,
        'athlete/training_programs.html',
        {'programs': programs}
    )


@login_required
def fitness_classes_view(request):

    try:
        user_profile = UserProfile.objects.get(
            user=request.user,
            role='ATHLETE'
        )
    except UserProfile.DoesNotExist:
        messages.error(request, 'Athlete access only.')
        return redirect('home')

    athlete = user_profile.athlete_details

    if request.method == 'POST':

        class_id = request.POST.get('class_id')

        try:
            fitness_class = FitnessClass.objects.get(
                id=class_id,
                is_active=True
            )
        except (FitnessClass.DoesNotExist, ValueError, TypeError):
            messages.error(request, 'Fitness class not found.')
            return redirect('fitness_classes')

        if fitness_class.class_date < timezone.localdate():
            messages.error(request, 'This class date has passed.')
            return redirect('fitness_classes')

        existing_booking = FitnessClassBooking.objects.filter(
            athlete=athlete,
            fitness_class=fitness_class
        ).exists()

        if existing_booking:
            messages.warning(
                request,
                'You have already booked this class.'
            )
            return redirect('fitness_classes')

        booking_count = FitnessClassBooking.objects.filter(
            fitness_class=fitness_class
        ).count()

        if booking_count >= fitness_class.capacity:
            messages.error(
                request,
                'Sorry, this class is fully booked.'
            )
            return redirect('fitness_classes')

        FitnessClassBooking.objects.create(
            athlete=athlete,
            fitness_class=fitness_class
        )

        messages.success(
            request,
            'Fitness class booked successfully!'
        )

        return redirect('fitness_classes')

    classes = FitnessClass.objects.filter(
        is_active=True,
        class_date__gte=timezone.localdate()
    ).order_by('class_date', 'start_time')

    bookings = FitnessClassBooking.objects.filter(
        athlete=athlete
    ).select_related('fitness_class')

    booked_class_ids = list(
        bookings.values_list('fitness_class_id', flat=True)
    )

    context = {
        'classes': classes,
        'bookings': bookings,
        'booked_class_ids': booked_class_ids,
    }

    return render(
        request,
        'athlete/fitness_classes.html',
        context
    )


@login_required
def fitness_records_view(request):

    try:
        user_profile = UserProfile.objects.get(
            user=request.user,
            role='ATHLETE'
        )
    except UserProfile.DoesNotExist:
        messages.error(request, 'Athlete access only.')
        return redirect('home')

    athlete = user_profile.athlete_details

    if request.method == 'POST':

        record_date = request.POST.get('record_date')
        workout_name = request.POST.get('workout_name')
        weight = request.POST.get('weight')
        duration_minutes = request.POST.get('duration_minutes')
        calories_burned = request.POST.get('calories_burned')
        notes = request.POST.get('notes')

        try:
            record_date = timezone.datetime.strptime(
                record_date,
                '%Y-%m-%d'
            ).date()

            if record_date > timezone.localdate():
                messages.error(
                    request,
                    'Record date cannot be in the future.'
                )
                return redirect('fitness_records')

            if not workout_name or not workout_name.strip():
                raise ValueError

            if not duration_minutes or int(duration_minutes) <= 0:
                raise ValueError

            FitnessRecord.objects.create(
                athlete=athlete,
                record_date=record_date,
                workout_name=workout_name.strip(),
                weight=float(weight) if weight else None,
                duration_minutes=int(duration_minutes),
                calories_burned=int(calories_burned) if calories_burned else None,
                notes=notes or ''
            )

            messages.success(
                request,
                'Fitness record saved successfully!'
            )

        except (ValueError, TypeError):
            messages.error(
                request,
                'Please enter valid fitness record details.'
            )

        return redirect('fitness_records')

    records = FitnessRecord.objects.filter(
        athlete=athlete
    ).order_by('-record_date', '-created_at')

    return render(
        request,
        'athlete/fitness_records.html',
        {'records': records}
    )


@login_required
def my_workout_schedules_view(request):

    try:
        user_profile = UserProfile.objects.get(
            user=request.user,
            role='ATHLETE'
        )
    except UserProfile.DoesNotExist:
        messages.error(request, 'Athlete access only.')
        return redirect('home')

    athlete = user_profile.athlete_details

    schedules = WorkoutSchedule.objects.filter(
        athlete=athlete
    ).select_related(
        'coach__user_profile__user'
    ).order_by('workout_date', 'start_time')

    context = {
        'schedules': schedules,
    }

    return render(
        request,
        'athlete/my_workout_schedules.html',
        context
    )
