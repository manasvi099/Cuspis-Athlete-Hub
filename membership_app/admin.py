
from django.contrib import admin
from .models import MembershipPlan, AthleteMembership


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'plan_type',
        'duration_days',
        'price',
        'is_active',
        'created_at',
    )

    list_filter = (
        'plan_type',
        'is_active',
    )

    search_fields = (
        'name',
        'description',
    )


@admin.register(AthleteMembership)
class AthleteMembershipAdmin(admin.ModelAdmin):

    list_display = (
        'athlete',
        'membership_plan',
        'start_date',
        'end_date',
        'status',
    )

    list_filter = (
        'status',
        'membership_plan',
    )

    search_fields = (
        'athlete__user_profile__user__username',
        'membership_plan__name',
    )
