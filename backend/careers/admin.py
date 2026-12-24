from django.contrib import admin
from .models import (
    SkillQuestion,
    AssessmentAttempt,
    AssessmentResponse,
)


@admin.register(SkillQuestion)
class SkillQuestionAdmin(admin.ModelAdmin):
    list_display = ('skill', 'level', 'is_active', 'created_at')
    list_filter = ('skill', 'level', 'is_active')
    search_fields = ('skill', 'question')


@admin.register(AssessmentAttempt)
class AssessmentAttemptAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'skill',
        'level',
        'score',
        'completed_at',
    )
    list_filter = ('skill', 'level')
    search_fields = ('user__username', 'skill')


@admin.register(AssessmentResponse)
class AssessmentResponseAdmin(admin.ModelAdmin):
    list_display = (
        'attempt',
        'question',
        'selected_option',
        'is_correct',
    )