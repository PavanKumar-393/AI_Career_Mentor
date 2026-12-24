
from django.contrib.auth.models import User
from django.db.models.functions import Lower
from rest_framework import serializers

from .models import UserProfile


class RegisterSerializer(serializers.ModelSerializer):

    full_name = serializers.CharField(write_only=True)
    email = serializers.EmailField(required=True, allow_blank=False)
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'password',
            'full_name',
        ]

    def validate_email(self, value):
        normalized_email = value.strip().lower()

        if User.objects.annotate(
            normalized_email=Lower('email')
        ).filter(
            normalized_email=normalized_email
        ).exists():
            raise serializers.ValidationError(
                'An account with this email already exists.'
            )

        return normalized_email

    def create(self, validated_data):
        full_name = validated_data.pop('full_name')
        password = validated_data.pop('password')

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        UserProfile.objects.create(
            user=user,
            full_name=full_name
        )

        return user


class UserProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProfile
        fields = [
            'full_name',
            'target_role',
            'target_role_uri',
            'experience_level',
            'learning_goal',
            'technical_skills',
            'skill_proficiency',
            'daily_learning_hours',
            'updated_at',
        ]
        read_only_fields = ['updated_at']

    def validate_technical_skills(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError(
                'Technical skills must be a list.'
            )

        unique_skills = []
        seen = set()

        for skill in value:
            if not isinstance(skill, str):
                raise serializers.ValidationError(
                    'Each skill must be text.'
                )

            skill = skill.strip()

            if not skill:
                continue

            normalized = skill.casefold()

            if normalized not in seen:
                seen.add(normalized)
                unique_skills.append(skill)

        return unique_skills
