from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken, AccessToken
from django.contrib.auth import authenticate, get_user_model
import hashlib, hmac

from .serializers import RegisterSerializer, UserSerializer, LoginSerializer

from django.conf import settings

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (AllowAny,)
    serializer_class = RegisterSerializer


class CustomTokenObtainPairView(TokenObtainPairView):
    """Login: Access token có role, Refresh token không"""
    permission_classes = (AllowAny,)

    def post(self, request, *args, **kwargs):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        # Authenticate user
        user = authenticate(username=username, password=password)
        if not user:
            return Response({"detail": "Username hoặc password không đúng"}, status=status.HTTP_401_UNAUTHORIZED)

        # ---------------- CREATE TOKENS ----------------
        refresh = RefreshToken.for_user(user)  # refresh token mặc định
        access = AccessToken.for_user(user)    # access token
        access['role'] = user.role.name if user.role else 'USER'  # chỉ thêm role cho access token

        # Encode token sang string
        refresh_str = str(refresh)
        access_str = str(access)

        # ---------------- BUILD RESPONSE ----------------
        data = {
            'refresh': refresh_str,
            'access': access_str,
            'access_role': user.role.name if user.role else 'USER',
            'username': user.username
        }

        # ---------------- SIGNATURE SHA-512 ----------------
        data_string = str(data)
        signature = hmac.new(
            settings.SECRET_KEY.encode(),
            data_string.encode(),
            hashlib.sha512
        ).hexdigest()
        data['signature'] = signature

        return Response(data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        try:
            refresh_token = request.data["refresh_token"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message": "Đăng xuất thành công"}, status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(generics.RetrieveUpdateAPIView):
    permission_classes = (IsAuthenticated,)
    serializer_class = UserSerializer
    require_signature = True
    require_ip_whitelist = False

    def get_object(self):
        return self.request.user
