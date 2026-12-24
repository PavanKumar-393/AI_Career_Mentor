
from django.urls import path

from .views import (
    AssessmentSkillsView,
    AssessmentQuestionsView,
    AssessmentSubmitView,
    AssessmentHistoryView,
    ESCOOccupationSearchView,
    CareerDomainListView,
    CareerDomainSkillsView,
)


urlpatterns = [
    # Existing skill assessment APIs
    path(
        'skills/',
        AssessmentSkillsView.as_view(),
        name='assessment-skills'
    ),
    path(
        'questions/',
        AssessmentQuestionsView.as_view(),
        name='assessment-questions'
    ),
    path(
        'submit/',
        AssessmentSubmitView.as_view(),
        name='assessment-submit'
    ),
    path(
        'history/',
        AssessmentHistoryView.as_view(),
        name='assessment-history'
    ),

    # Existing ESCO occupation search API
    path(
        'search/',
        ESCOOccupationSearchView.as_view(),
        name='esco-occupation-search'
    ),

    # New career domain APIs
    path(
        'domains/',
        CareerDomainListView.as_view(),
        name='career-domains'
    ),
    path(
        'domains/<int:domain_id>/skills/',
        CareerDomainSkillsView.as_view(),
        name='career-domain-skills'
    ),
]
