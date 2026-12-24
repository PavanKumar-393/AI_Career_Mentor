
from django.db import models
from django.conf import settings


class CareerDomain(models.Model):

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class CareerSkill(models.Model):

    name = models.CharField(max_length=100, unique=True)

    domains = models.ManyToManyField(
        CareerDomain,
        related_name='skills'
    )

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class SkillQuestion(models.Model):

    LEVEL_CHOICES = [
        ('beginner', 'Easy'),
        ('intermediate', 'Medium'),
        ('advanced', 'Hard'),
    ]

    skill = models.CharField(max_length=100)

    career_skill = models.ForeignKey(
        CareerSkill,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='questions'
    )

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES
    )

    question = models.TextField()

    options = models.JSONField()

    correct_option = models.PositiveIntegerField()

    explanation = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['skill', 'level', 'id']

    def __str__(self):
        return f'{self.skill} - {self.level}'


class AssessmentAttempt(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='assessment_attempts'
    )

    domain = models.ForeignKey(
        CareerDomain,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assessment_attempts'
    )

    skill = models.CharField(max_length=100)

    level = models.CharField(max_length=20)

    total_questions = models.PositiveIntegerField(default=0)

    correct_answers = models.PositiveIntegerField(default=0)

    score = models.FloatField(default=0)

    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-completed_at']

    def __str__(self):
        return f'{self.user} - {self.skill} - {self.score}%'


class AssessmentResponse(models.Model):

    attempt = models.ForeignKey(
        AssessmentAttempt,
        on_delete=models.CASCADE,
        related_name='responses'
    )

    question = models.ForeignKey(
        SkillQuestion,
        on_delete=models.CASCADE
    )

    selected_option = models.PositiveIntegerField()

    is_correct = models.BooleanField(default=False)

    class Meta:
        unique_together = ('attempt', 'question')

    def __str__(self):
        return f'{self.attempt} - Question {self.question_id}'
