from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.MessageListCreate.as_view(), name='list'),
    path('<int:pk>/', views.MessageDetails.as_view(), name='message-details'),
]
