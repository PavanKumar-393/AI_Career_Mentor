
from rest_framework import serializers
from .models import LearningActivity
from .models import Lesson, LessonProgress

class LearningActivitySerializer(serializers.ModelSerializer):

    class Meta:
        model = LearningActivity
        fields = [
            'id',
            'activity_type',
            'title',
            'duration_minutes',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']



class LessonSerializer(serializers.ModelSerializer):

    module_name = serializers.CharField(
        source='get_module_display',
        read_only=True
    )

    is_completed = serializers.SerializerMethodField()
    completed_at = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = [
            'id',
            'module',
            'module_name',
            'career_track',
            'title',
            'description',
            'skill_tags',
            'order',
            'is_completed',
            'completed_at',
        ]

    def get_user_progress(self, obj):
        progress_records = getattr(
            obj,
            'current_user_progress',
            []
        )
        return progress_records[0] if progress_records else None

    def get_is_completed(self, obj):
        progress = self.get_user_progress(obj)
        return bool(progress and progress.completed_at)

    def get_completed_at(self, obj):
        progress = self.get_user_progress(obj)
        return progress.completed_at if progress else None
