from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('dj_rest_auth.urls'), name='auth'),
    path('api/auth/registration/', include('dj_rest_auth.registration.urls')),
    path('api/message/', include('apps.message.urls'), name='message'),
    path("api/", include("apps.expenses.urls")),

]
