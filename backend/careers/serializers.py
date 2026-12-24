
from rest_framework import serializers
from .models import (
    SkillQuestion,
    AssessmentAttempt,
    AssessmentResponse,
    CareerDomain,
    CareerSkill,
)


class SkillQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillQuestion
        fields = [
            'id',
            'skill',
            'level',
            'question',
            'options',
        ]


class AssessmentResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssessmentResponse
        fields = [
            'id',
            'question',
            'selected_option',
            'is_correct',
        ]
        read_only_fields = ['is_correct']


class AssessmentAttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssessmentAttempt
        fields = [
            'id',
            'skill',
            'level',
            'total_questions',
            'correct_answers',
            'score',
            'completed_at',
        ]
        read_only_fields = fields


class CareerSkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerSkill
        fields = ['id', 'name']


class CareerDomainSerializer(serializers.ModelSerializer):
    skill_count = serializers.SerializerMethodField()

    class Meta:
        model = CareerDomain
        fields = [
            'id',
            'name',
            'slug',
            'description',
            'skill_count',
        ]

    def get_skill_count(self, obj):
        return obj.skills.count()