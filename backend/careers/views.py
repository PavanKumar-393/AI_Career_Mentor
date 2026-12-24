
from django.db import transaction
from django.db.models import Count
from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response



from rest_framework.permissions import IsAuthenticated

from rest_framework import status

from .services import search_esco_occupations

from .models import (
    SkillQuestion,
    AssessmentAttempt,
    AssessmentResponse,
    CareerDomain,
    CareerSkill,
)

from .serializers import (
    SkillQuestionSerializer,
    AssessmentAttemptSerializer,
    CareerDomainSerializer,
    CareerSkillSerializer,
)

from .serializers import (
    SkillQuestionSerializer,
    AssessmentAttemptSerializer,
)


# Get available assessment skills
class AssessmentSkillsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        skills = (
            SkillQuestion.objects
            .filter(is_active=True)
            .values('skill')
            .annotate(question_count=Count('id'))
            .order_by('skill')
        )

        return Response(list(skills))

# Get assessment questions
class AssessmentQuestionsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        skill = request.data.get('skill')
        level = request.data.get('level')

        # Every assessment contains exactly 15 questions
        count = 15

        if not skill or not level:
            return Response(
                {'error': 'Skill and level are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not isinstance(skill, str) or not skill.strip():
            return Response(
                {'error': 'Invalid skill.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if level not in ['beginner', 'intermediate', 'advanced']:
            return Response(
                {'error': 'Invalid assessment level.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Find questions previously answered by this user
        previously_answered = AssessmentResponse.objects.filter(
            attempt__user=request.user,
            attempt__skill__iexact=skill.strip(),
            attempt__level=level
        ).values_list('question_id', flat=True)

        # Prefer questions the user has never answered
        unseen_questions = SkillQuestion.objects.filter(
            skill__iexact=skill.strip(),
            level=level,
            is_active=True
        ).exclude(
            id__in=previously_answered
        ).order_by('?')

        questions = list(unseen_questions[:count])

        # Fill remaining slots when unseen questions are insufficient
        if len(questions) < count:
            selected_ids = [question.id for question in questions]

            remaining_questions = SkillQuestion.objects.filter(
                skill__iexact=skill.strip(),
                level=level,
                is_active=True
            ).exclude(
                id__in=selected_ids
            ).order_by('?')

            remaining_count = count - len(questions)

            questions.extend(
                list(remaining_questions[:remaining_count])
            )

        if len(questions) < count:
            return Response(
                {
                    'error': 'Not enough questions available for this skill and level.',
                    'available_questions': len(questions),
                    'required_questions': count,
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = SkillQuestionSerializer(questions, many=True)

        return Response({
            'skill': skill.strip(),
            'level': level,
            'total_questions': len(questions),
            'questions': serializer.data,
        })


# Submit and evaluate assessment
class AssessmentSubmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        skill = request.data.get('skill')
        level = request.data.get('level')
        answers = request.data.get('answers')

        if (
            not isinstance(skill, str)
            or not skill.strip()
            or not level
            or not isinstance(answers, list)
        ):
            return Response(
                {'error': 'Skill, level and answers are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if level not in ['beginner', 'intermediate', 'advanced']:
            return Response(
                {'error': 'Invalid assessment level.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if len(answers) != 15:
            return Response(
        {'error': 'An assessment must contain exactly 15 answers.'},
        status=status.HTTP_400_BAD_REQUEST
    )

        question_ids = []
        selected_answers = {}

        for answer in answers:
            if not isinstance(answer, dict):
                return Response(
                    {'error': 'Invalid answer format.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            question_id = answer.get('question_id')
            selected_option = answer.get('selected_option')

            if (
                isinstance(question_id, bool)
                or not isinstance(question_id, int)
                or isinstance(selected_option, bool)
                or not isinstance(selected_option, int)
            ):
                return Response(
                    {'error': 'Question IDs and selected options must be integers.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if question_id in selected_answers:
                return Response(
                    {'error': 'Duplicate question answers are not allowed.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            question_ids.append(question_id)
            selected_answers[question_id] = selected_option

        questions = list(
            SkillQuestion.objects.filter(
                id__in=question_ids,
                skill__iexact=skill.strip(),
                level=level,
                is_active=True
            )
        )

        if len(questions) != len(question_ids):
            return Response(
                {'error': 'One or more questions are invalid.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        correct_count = 0
        response_records = []
        feedback = []

        for question in questions:
            selected_option = selected_answers[question.id]

            if (
                selected_option < 0
                or selected_option >= len(question.options)
            ):
                return Response(
                    {'error': 'An answer contains an invalid option.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            is_correct = selected_option == question.correct_option

            if is_correct:
                correct_count += 1

            response_records.append(
                AssessmentResponse(
                    question=question,
                    selected_option=selected_option,
                    is_correct=is_correct,
                )
            )

            feedback.append({
                'question_id': question.id,
                'question': question.question,
                'selected_option': selected_option,
                'correct_option': question.correct_option,
                'is_correct': is_correct,
                'explanation': question.explanation,
            })

        total_questions = len(questions)
        score = round((correct_count / total_questions) * 100, 2)

        with transaction.atomic():
            attempt = AssessmentAttempt.objects.create(
                user=request.user,
                skill=skill.strip(),
                level=level,
                total_questions=total_questions,
                correct_answers=correct_count,
                score=score,
            )

            for record in response_records:
                record.attempt = attempt

            AssessmentResponse.objects.bulk_create(response_records)

        return Response({
            'message': 'Assessment completed successfully.',
            'result': AssessmentAttemptSerializer(attempt).data,
            'feedback': feedback,
        }, status=status.HTTP_201_CREATED)


# Get the logged-in user's assessment history
class AssessmentHistoryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        attempts = AssessmentAttempt.objects.filter(
            user=request.user
        )

        serializer = AssessmentAttemptSerializer(
            attempts,
            many=True
        )

        return Response(serializer.data)



class ESCOOccupationSearchView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        query = request.query_params.get("q", "").strip()

        if not query:
            return Response(
                {"error": "Search query is required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            limit = min(int(request.query_params.get("limit", 20)), 50)
            offset = max(int(request.query_params.get("offset", 0)), 0)

            result = search_esco_occupations(
                query=query,
                limit=limit,
                offset=offset
            )

            return Response(result)

        except ValueError:
            return Response(
                {"error": "Invalid limit or offset."},
                status=status.HTTP_400_BAD_REQUEST
            )

        except Exception:
            return Response(
                {"error": "Unable to fetch occupations from ESCO."},
                status=status.HTTP_502_BAD_GATEWAY
            )




# Get all available career domains
class CareerDomainListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        domains = CareerDomain.objects.filter(
            is_active=True
        ).prefetch_related('skills')

        serializer = CareerDomainSerializer(
            domains,
            many=True
        )

        return Response(serializer.data)


# Get skills belonging to a selected career domain
class CareerDomainSkillsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, domain_id):
        try:
            domain = CareerDomain.objects.get(
                id=domain_id,
                is_active=True
            )
        except CareerDomain.DoesNotExist:
            return Response(
                {'error': 'Career domain not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        skills = domain.skills.filter(
            is_active=True
        )

        serializer = CareerSkillSerializer(
            skills,
            many=True
        )

        return Response({
            'domain_id': domain.id,
            'domain': domain.name,
            'total_skills': skills.count(),
            'skills': serializer.data,
        })