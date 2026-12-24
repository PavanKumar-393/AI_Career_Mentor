
from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):

    EXPERIENCE_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    full_name = models.CharField(max_length=150)

    target_role = models.CharField(
    max_length=100,
    blank=True,
    default=''
)
    target_role_uri = models.URLField(
    max_length=500,
    blank=True,
    default=''
)

    experience_level = models.CharField(
        max_length=20,
        choices=EXPERIENCE_CHOICES,
        default='beginner'
    )

    learning_goal = models.TextField(blank=True)

    technical_skills = models.JSONField(
        default=list,
        blank=True
    )
    skill_proficiency = models.JSONField(
    default=dict,
    blank=True
)

    daily_learning_hours = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        default=2.0
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username


class RevokedRefreshToken(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='revoked_refresh_tokens'
    )

    jti = models.CharField(max_length=255, unique=True)

    expires_at = models.DateTimeField()

    revoked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Revoked token for {self.user.username}"
