# securityjwt/security/urls.py
from django.urls import path
from .views import RegisterView, CustomTokenObtainPairView, LogoutView, UserProfileView
from rest_framework_simplejwt.views import TokenRefreshView

app_name = 'security'

urlpatterns = [
    # Đăng ký user mới
    path('register/', RegisterView.as_view(), name='register'),

    # Login → trả access token + refresh token
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),

    # Refresh access token từ refresh token
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Logout → blacklist refresh token
    path('logout/', LogoutView.as_view(), name='logout'),

    # Profile của user đang đăng nhập (GET, PATCH, PUT)
    path('profile/', UserProfileView.as_view(), name='user_profile'),
]
