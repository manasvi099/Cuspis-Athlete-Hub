
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from accounts.models import UserProfile
from athlete.models import AthleteProfile
from .models import MembershipPlan, AthleteMembership


@login_required
def membership_plans_view(request):

    plans = MembershipPlan.objects.filter(
        is_active=True
    ).order_by('price')

    context = {
        'plans': plans,
    }

    return render(
        request,
        'membership_app/membership_plans.html',
        context
    )


@login_required
def my_memberships_view(request):

    try:
        user_profile = UserProfile.objects.get(
            user=request.user,
            role='ATHLETE'
        )

        athlete = AthleteProfile.objects.get(
            user_profile=user_profile
        )

    except (
        UserProfile.DoesNotExist,
        AthleteProfile.DoesNotExist
    ):
        messages.error(
            request,
            'Athlete access only.'
        )
        return redirect('home')

    memberships = AthleteMembership.objects.filter(
        athlete=athlete
    ).select_related(
        'membership_plan'
    ).order_by('-created_at')

    context = {
        'memberships': memberships,
    }

    return render(
        request,
        'membership_app/my_memberships.html',
        context
    )
