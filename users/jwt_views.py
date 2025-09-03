# users/jwt_views.py
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers
from django.contrib.auth.hashers import check_password
from .models import User

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Default serializer o'rniga biz custom tekshiruv qilamiz:
    - foydalanuvchini users.User modelidan topamiz
    - passwordni check_password bilan tekshiramiz
    """
    username_field = 'username'  # biz username orqali login qilamiz

    # bu yerda input: username, password
    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        # userni topish (username yoki email bilan topishni xohlasang o'zgartir)
        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError("Username yoki password xato.")

        # agar parol hashed bo'lsa check_password ishlatamiz
        if not check_password(password, user.password):
            raise serializers.ValidationError("Username yoki password xato.")

        # SimpleJWT token yaratish uchun RefreshToken dan foydalanamiz
        refresh = self.get_token(user)

        data = {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }

        # agar user haqida qo'shimcha data jo'natmoqchi bo'lsang:
        data['user'] = {
            'id': user.id,
            'username': user.username,
            'first_name': getattr(user, 'first_name', ''),
            'role': getattr(user, 'role', ''),
            'email': getattr(user, 'email', ''),
        }

        return data

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
    permission_classes = []  # AllowAny; token olish uchun avval autentifikatsiya shart emas
