from django.urls import path
from .views import ChatMessageView

from .views import (
    ConversationListCreateView,
    ConversationDetailView,
)

urlpatterns = [
    path(
        'conversations/',
        ConversationListCreateView.as_view(),
        name='conversation-list-create'
    ),
    path(
        'conversations/<int:pk>/',
        ConversationDetailView.as_view(),
        name='conversation-detail'
    ),
    path(
    'conversations/<int:pk>/messages/',
    ChatMessageView.as_view(),
    name='conversation-chat'
),
]