
from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', include('accounts.urls')),

    path('athlete/', include('athlete.urls')),

    path('coach/', include('coach.urls')),

    path('membership/', include('membership_app.urls')),

    path('', include('admin_panel.urls')),

]
