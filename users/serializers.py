import random
from rest_framework import serializers
from .models import User
from django.core.mail import send_mail
from django.contrib.auth import authenticate

class Registerserializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(style={'input_type': 'password'}, write_only=True)

    class Meta:
        model = User
        fields = ['name', 'username', 'email', 'phone', 'password', 'confirm_password']
        extra_kwargs = {'password': {'write_only': True}}

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return data 

    def create(self, validated_data):
        otp = str(random.randint(1000, 9999))
        validated_data.pop('confirm_password')

        user = User.objects.create_user(
            name=validated_data['name'],
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            phone=validated_data['phone'],
            otp=otp,
            is_active=False
        )

        send_mail(
            subject='Verification',
            message=f'Your OTP is: {otp}',
            from_email='nauman1283@gmail.com',
            recipient_list=[user.email],
            fail_silently=False
        )
        return user 


class OtpVerificationSerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField()

    def validate(self, data):
        email = data.get('email')
        otp = data.get('otp')
        try:
            user = User.objects.get(email=email, otp=otp, is_active=False)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid OTP or user already verified.")

        data['user'] = user
        return data

    def save(self, **kwargs):
        user = self.validated_data['user']
        user.is_active = True
        user.otp = None  
        user.save()
        return user

class LoginSerializer(serializers.Serializer):
    username=serializers.CharField()
    password=serializers.CharField()

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        user = authenticate(username=username, password=password)

        if user is None:
            raise serializers.ValidationError("Incorrect username or password OR Account not verified.")

        data['user'] = user
        return data