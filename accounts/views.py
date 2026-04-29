from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import UserRegisterSerializer
from django.contrib.auth import authenticate

import logging

logger = logging.getLogger(__name__)        

class RegisterView(APIView):  

    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user =serializer.save()
            logger.info(f'User Registerd Successfully : {user.id}')
            return Response(
                {"message": "User registered successfully"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
class LoginView(APIView):
    
    def post(self,request):
        email = request.data.get('email')
        password = request.data.get('password')
        
        user = authenticate(username=email,password=password)
        
        if user is None:
            logger.warning(f'Worng email :{email}')
            return Response({'error':'Invalid credentails'},status=400)

        refresh = RefreshToken.for_user(user)
        
        logger.info(f'Login success user_id={user.id}')
        return Response({
            
            "refresh":str(refresh),
            "access":str(refresh.access_token),
            "user_id":user.id,
            "email": user.email,
            
            
            
            
        })
        
        
