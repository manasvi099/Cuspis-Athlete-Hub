
from django.urls import path
from . import views

urlpatterns = [

    path(
        'plans/',
        views.membership_plans_view,
        name='membership_plans'
    ),

    path(
        'my-memberships/',
        views.my_memberships_view,
        name='my_memberships'
    ),

]
