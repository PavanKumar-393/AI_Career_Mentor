
from django.urls import path

from .views import (
    LearningActivityListCreateView,
    LessonListView,
    LessonCompletionView,
)

urlpatterns = [
    path(
        'activities/',
        LearningActivityListCreateView.as_view(),
        name='learning-activities'
    ),
    path(
        'lessons/',
        LessonListView.as_view(),
        name='lesson-list'
    ),
    path(
        'lessons/<int:lesson_id>/complete/',
        LessonCompletionView.as_view(),
        name='lesson-complete'
    ),
]
