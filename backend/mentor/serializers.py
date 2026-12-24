
from rest_framework import serializers

from .models import Conversation, Message


class MessageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Message
        fields = [
            'id',
            'role',
            'content',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'role',
            'content',
            'created_at',
        ]


class ConversationSerializer(serializers.ModelSerializer):

    messages = MessageSerializer(many=True, read_only=True)

    class Meta:
        model = Conversation
        fields = [
            'id',
            'title',
            'created_at',
            'updated_at',
            'messages',
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
            'messages',
        ]


class ChatMessageSerializer(serializers.Serializer):

    content = serializers.CharField(
        required=True,
        allow_blank=False,
        trim_whitespace=True,
        max_length=5000
    )

    def validate_content(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                "Message cannot be empty."
            )

        return value