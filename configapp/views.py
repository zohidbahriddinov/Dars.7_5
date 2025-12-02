from django.shortcuts import render
from drf_yasg.utils import swagger_auto_schema
from .serializers import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from rest_framework.views import *
from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
# Create your views here.
    
class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class TodoViewSet(ModelViewSet):
   queryset = Todo.objects.all()
   serializer_class = TodoSerializer
   permission_classes = [IsAuthenticated]

   def get_queryset(self):
      return Todo.objects.filter(user = self.request.user)
   
   def perform_create(self, serializer):
      serializer.save(user = self.request.user)

      
   @action(detail=False, methods=['get'])
   def completed(self, request):
        todos = Todo.objects.filter(user=request.user, completed=True)
        serializer = self.get_serializer(todos, many=True)
        return Response(serializer.data)

 
   @action(detail=False, methods=['get'])
   def pending(self, request):
        todos = Todo.objects.filter(user=request.user, completed=False)
        serializer = self.get_serializer(todos, many=True)
        return Response(serializer.data)
   

   @action(detail=False, methods=['get'])
   def stats(self, request):
        user = request.user
        total = Todo.objects.filter(user=user).count()
        completed = Todo.objects.filter(user=user, completed=True).count()
        pending = Todo.objects.filter(user=user, completed=False).count()

        return Response({
            "total": total,
            "completed": completed,
            "pending": pending
        })