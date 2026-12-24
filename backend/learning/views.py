
from rest_framework import generics, permissions
from .models import LearningActivity, Lesson, LessonProgress
from .serializers import LearningActivitySerializer

from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Lesson, LessonProgress
from .serializers import LessonSerializer

from django.db.models import Prefetch
class LearningActivityListCreateView(generics.ListCreateAPIView):
    serializer_class = LearningActivitySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return LearningActivity.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)



class LessonListView(generics.ListAPIView):
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        profile = getattr(user, 'profile', None)

        target_role = (
            profile.target_role.strip().lower()
            if profile and profile.target_role
            else ''
        )

        # No career selected: show no lessons
        if not target_role:
            return Lesson.objects.none()

        if 'java' in target_role:
            career_track = 'java_developer'
        elif 'frontend' in target_role or 'front-end' in target_role:
            career_track = 'frontend_developer'
        else:
            career_track = 'python_full_stack'

        user_progress = LessonProgress.objects.filter(user=user)

        return Lesson.objects.filter(
            career_track__in=[career_track, 'shared']
        ).prefetch_related(
            Prefetch(
                'user_progress',
                queryset=user_progress,
                to_attr='current_user_progress'
            )
        )



class LessonCompletionView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, lesson_id):
        try:
            lesson = Lesson.objects.get(id=lesson_id)
        except Lesson.DoesNotExist:
            return Response(
                {'error': 'Lesson not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        progress, created = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson
        )

        if progress.completed_at is None:
            from django.utils import timezone
            progress.completed_at = timezone.now()
            progress.save(update_fields=['completed_at'])

        return Response(
            {
                'message': 'Lesson marked as completed.',
                'lesson_id': lesson.id,
                'is_completed': True,
                'completed_at': progress.completed_at,
            },
            status=status.HTTP_200_OK
        )


    def delete(self, request, lesson_id):
        try:
            lesson = Lesson.objects.get(id=lesson_id)
        except Lesson.DoesNotExist:
            return Response(
                {'error': 'Lesson not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        progress = LessonProgress.objects.filter(
            user=request.user,
            lesson=lesson
        ).first()

        if progress and progress.completed_at is not None:
            progress.completed_at = None
            progress.save(update_fields=['completed_at'])

        return Response({
            'message': 'Lesson marked as incomplete.',
            'lesson_id': lesson.id,
            'is_completed': False,
            'completed_at': None,
        }, status=status.HTTP_200_OK)

