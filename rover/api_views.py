from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Rover
from .serializers import RoverSerializer


class RoverListCreate(APIView):

    def get(self, request):
        rovers = Rover.objects.all()
        serializer = RoverSerializer(rovers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = RoverSerializer(data=request.data)
        if serializer.is_valid():
            rover = serializer.save()
            return Response(RoverSerializer(rover).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
