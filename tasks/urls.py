from django.urls import path, include
from .views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('', TaskAPIView)

urlpatterns = [
    path("", include(router.urls)),


    # # Generic views
    # path("", TaskListAPIView.as_view(), name="task-list-api"),
    # path("create/", TaskCreateAPIView.as_view(), name="task-list-create-api"),
    # path("<int:task_id>/", TaskDetailAPIView.as_view(), name="task-detail"),
    # path("<int:task_id>/update/", TaskUpdateAPIView.as_view(), name="task-update"),
    # path("<int:task_id>/delete/", TaskDestroyAPIView.as_view(), name="task-delete"),
    # path("", TaskListCreateAPIView.as_view(), name="task-list-create-api"),
    # path("<int:pk>/", TaskDetailUpdateDeleteAPIView.as_view(), name="task-detail-update-delete-api"),

    # API view
    # path("", TaskCreateAPIView.as_view(), name="task-list-create-api"),
    # path("<int:task_id>/", TaskUpdateDeleteAPIView.as_view(), name="task-detail-update-delete-api"),

    # Function-based views
    # path("", task_list_create_api_view, name="task-list-create-api"),
    # path("<int:task_id>/", task_detail_update_delete_api_view, name="task-detail-update-delete-api"),
    # path("<int:task_id>/complete/", complete_task_api_view, name="complete"),
    # path('', task_list_api_view, name='task-list-api'),
    # path('create/', task_create_api_view, name='task-create-api'),
    # path('c/', task_create_with_serializer_api_view, name='task-create-with-serializer-api'),
]
