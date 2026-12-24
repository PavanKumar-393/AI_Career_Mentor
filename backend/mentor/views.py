
from rest_framework import generics, permissions

from .models import Conversation
from .serializers import ConversationSerializer
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Conversation, Message
from .serializers import (
    ConversationSerializer,
    ChatMessageSerializer,
    MessageSerializer,
)

from accounts.models import UserProfile
from .ai_service import generate_ai_response

class ConversationListCreateView(generics.ListCreateAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(
            user=self.request.user
        ).order_by('-updated_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ConversationDetailView(generics.RetrieveDestroyAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Conversation.objects.filter(
            user=self.request.user
        )
class ChatMessageView(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):

        # Validate incoming message
        serializer = ChatMessageSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user_content = serializer.validated_data['content']
        # Retrieve the logged-in user's learning profile
        learner_profile = UserProfile.objects.get(user=request.user)

        profile_context = {
    'full_name': learner_profile.full_name,
    'target_role': learner_profile.target_role,
    'experience_level': learner_profile.experience_level,
    'learning_goal': learner_profile.learning_goal,
    'technical_skills': learner_profile.technical_skills,
    'skill_proficiency': learner_profile.skill_proficiency,
    'daily_learning_hours': float(learner_profile.daily_learning_hours),
}

        # Retrieve only conversations owned by this user
        conversation = get_object_or_404(
            Conversation,
            pk=pk,
            user=request.user
        )

        # Load the latest 20 messages for AI context
        previous_messages = list(
            conversation.messages
            .order_by('-created_at')[:20]
        )

        previous_messages.reverse()

        chat_history = [
            {
                'role': message.role,
                'content': message.content
            }
            for message in previous_messages
        ]

        # Add the current user message
        chat_history.append({
            'role': 'user',
            'content': user_content
        })

        # Generate AI response
        try:
            ai_content = generate_ai_response(
    chat_history,
    learner_profile=profile_context
)

            if not ai_content:
                raise ValueError("Empty AI response")

        except Exception:
            return Response(
                {
                    'detail': 'The AI mentor is temporarily unavailable. Please try again.'
                },
                status=status.HTTP_502_BAD_GATEWAY
            )

        # Save both messages in MySQL
        user_message = Message.objects.create(
            conversation=conversation,
            role='user',
            content=user_content
        )

        assistant_message = Message.objects.create(
            conversation=conversation,
            role='assistant',
            content=ai_content
        )

        # Update conversation activity
        conversation.save()

        return Response(
            {
                'conversation_id': conversation.id,
                'user_message': MessageSerializer(user_message).data,
                'assistant_message': MessageSerializer(assistant_message).data,
            },
            status=status.HTTP_200_OK
        )