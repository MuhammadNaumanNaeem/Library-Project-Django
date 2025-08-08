from django.urls import path 
from .views import *


from rest_framework_simplejwt.views import TokenVerifyView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('register/', RegisterAPI.as_view(), name='register'),
    path('otpverification/', OtpVerifyAPI.as_view(), name='otpverification'),

    
    path('login/',LoginAPI.as_view(),name='login')
]