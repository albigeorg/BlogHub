from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegisterSerializer,ChangePasswordSerializer

from rest_framework.permissions import AllowAny
from rest_framework.permissions import IsAuthenticated

# Create your views here.


class RegisterAPIView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(data = request.data)

        if serializer.is_valid():

            serializer.save()

            return Response({

                'message' : "User Created"
            },
            status=status.HTTP_201_CREATED
            )

        else:

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )


class ProfileAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        if user and user.is_active:

            username = user.username
            email = user.email

            return Response(
                {
                    'username' : username,
                    'email' : email
                },
                status=status.HTTP_200_OK
            )


class ChangePasswordAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ChangePasswordSerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():

            user = request.user
            new_password = serializer.validated_data['new_password']

            user.set_password(new_password)
            user.save()

            return Response(
                {
                    'message': 'Password changed successfully.'
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )