from django.urls import path
from .views import RegisterAPIView,ProfileAPIView,ChangePasswordAPIView

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns = [

    path('register/',RegisterAPIView.as_view(),name='register'),

    path('login/', TokenObtainPairView.as_view(), name='login'),

    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('profile/', ProfileAPIView.as_view(),name='profile'),
    path('change-password/',ChangePasswordAPIView.as_view(),name='change_password'),
]