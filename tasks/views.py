from django.tasks import task
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializers import TaskSerializer
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .permissions import *
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.viewsets import ModelViewSet


class TaskAPIView(ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["id", "completed"]
    search_fields = ['title', 'description']


# class TaskListCreateAPIView(generics.ListCreateAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
#     permission_classes = [IsAuthenticated]
#     filter_backends = [DjangoFilterBackend]
#     filterset_fields = ["id", "completed"]
#     search_fields = ['title', 'description']


# class TaskDetailUpdateDeleteAPIView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer


# class TaskCreateAPIView(generics.CreateAPIView):
#     serializer_class = TaskSerializer
#     permission_classes = [IsAuthenticated]

# class TaskListAPIView(generics.ListAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
#     permission_classes = [IsAuthenticated]
#     filter_backends = [DjangoFilterBackend]
#     filterset_fields = ["id", "completed"]
#     search_fields = ['title', 'description']


# class TaskDetailAPIView(generics.RetrieveAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer

# class TaskUpdateAPIView(generics.UpdateAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer

# class TaskDestroyAPIView(generics.DestroyAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer


# class TaskCreateAPIView(APIView):
#     permission_classes = [IsAuthenticated]
#
#     def get(self, request):
#         tasks = Task.objects.filter(user=request.user)
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     def post(self, request):
#         serializer = TaskSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class TaskUpdateDeleteAPIView(APIView):
#     permission_classes = [IsAuthenticated]
#
#     def get(self, request, task_id):
#         task = Task.objects.filter(id=task_id).first()
#         if not task:
#             return Response({"error": "Task not found."}, status=status.HTTP_404_NOT_FOUND)
#         serializer = TaskSerializer(task)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#
#     def put(self, request, task_id):
#         task = Task.objects.filter(id=task_id).first()
#         if not task:
#             return Response({"error": "Task not found."}, status=status.HTTP_404_NOT_FOUND)
#         serializer = TaskSerializer(task, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def patch(self, request, task_id):
#         task = Task.objects.filter(id=task_id).first()
#         if not task:
#             return Response({"error": "Task not found."}, status=status.HTTP_404_NOT_FOUND)
#         serializer = TaskSerializer(task, data=request.data, partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     def delete(self, request, task_id):
#         task = Task.objects.filter(id=task_id).first()
#         if not task:
#             return Response({"error": "Task not found."}, status=status.HTTP_404_NOT_FOUND)
#         task.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
