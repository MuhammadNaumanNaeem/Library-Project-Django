from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import *


from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class RegisterAPI(APIView):
    def post(self, request):
        try:
            serializer = Registerserializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({'status': 200,'message': 'Registration successful. Please check your email for the OTP.','data': serializer.data })
            return Response({'status': 400,'message': 'Validation failed.','errors': serializer.errors})
        except Exception as e:
            print('Error Message:', e)
            return Response({'status': 500,'message': 'Internal Server Error','error': str(e)})

class OtpVerifyAPI(APIView):
    def post(self, request):
        try:
            serializer = OtpVerificationSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({'status': 200, 'message': 'OTP verified. Your account is now active.'})
            return Response({'status': 400, 'message': 'Invalid OTP or Email', 'errors': serializer.errors})
        except Exception as e:
            print('Error Message:', e)
            return Response({'status': 500,'message': 'Internal Server Error','error': str(e)})
        
class LoginAPI(APIView):
    def post (self,request):
        try:
            serializers= LoginSerializer(data=request.data)
            if serializers.is_valid():
                user=serializers.validated_data['user']

                refresh = RefreshToken.for_user(user)
                return Response({'status':200, 'message': 'Login Successful.','access': str(refresh.access_token),'refresh': str(refresh),})
            
            return Response({'status':400, 'message': 'Invalid Username or Password','errors':serializers.errors})
        except Exception as e:
            print('Error Message:' ,e)
            return Response ({'status': 500, 'message':'Internal Server Error.','error':str(e)})
