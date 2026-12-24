
from django.conf import settings
from django.db import models


class LearningActivity(models.Model):

    ACTIVITY_TYPES = [
        ('study', 'Study Session'),
        ('lesson', 'Completed Lesson'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='learning_activities'
    )

    activity_type = models.CharField(
        max_length=20,
        choices=ACTIVITY_TYPES
    )

    title = models.CharField(max_length=200)

    duration_minutes = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
        ]

    def __str__(self):
        return f"{self.title} - {self.user}"


class Lesson(models.Model):

    MODULE_CHOICES = [
        ('python', 'Python Fundamentals'),
        ('django', 'Django & REST APIs'),
        ('java', 'Java Fundamentals'),
        ('jdbc', 'Java Database Connectivity'),
        ('spring', 'Spring Boot & REST APIs'),
        ('sql', 'SQL & Databases'),
        ('frontend', 'Frontend Development'),
        ('projects', 'Development Projects'),
        ('career', 'Career Preparation'),
    ]

    module = models.CharField(
        max_length=30,
        choices=MODULE_CHOICES
    )

    career_track = models.CharField(
        max_length=60,
        default='python_full_stack',
        db_index=True
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    skill_tags = models.JSONField(
        default=list,
        blank=True
    )

    order = models.PositiveIntegerField(unique=True)

    class Meta:
        ordering = ['order']
        constraints = [
            models.UniqueConstraint(
                fields=['career_track', 'title'],
                name='unique_lesson_title_per_track'
            )
        ]

    def __str__(self):
        return f"{self.title} - {self.career_track}"


class LessonProgress(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='lesson_progress'
    )

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='user_progress'
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'lesson'],
                name='unique_user_lesson_progress'
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.lesson}"
