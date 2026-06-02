
from rest_framework.decorators import api_view
from rest_framework.response import Response


from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token

from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from .serializers import (
    RegisterSerializer,
    LoginSerializer,
    ProfileSerializer
)
@api_view(['POST'])
def register(request):

    serializer = RegisterSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response({
            "message": "User Registered Successfully"
        })

    return Response(serializer.errors)

@api_view(['POST'])
def login(request):

    serializer = LoginSerializer(data=request.data)

    if serializer.is_valid():

        username = serializer.validated_data['username']
        password = serializer.validated_data['password']

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            token, created = Token.objects.get_or_create(
                user=user
            )

            return Response({
                "token": token.key,
                "role": user.role
            })

        return Response({
            "error": "Invalid Credentials"
        })

    return Response(serializer.errors)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):

    serializer = ProfileSerializer(
        request.user
    )

    return Response(serializer.data)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):

    request.user.auth_token.delete()

    return Response({
        "message": "Logged Out Successfully"
    })
