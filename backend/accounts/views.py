
from datetime import datetime, timezone as datetime_timezone

from django.contrib.auth import get_user_model

from rest_framework import generics, permissions, serializers, status
from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView
from .models import RevokedRefreshToken, UserProfile
from .serializers import RegisterSerializer, UserProfileSerializer

from django.db import IntegrityError, transaction
User = get_user_model()


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class CurrentUserView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        profile = getattr(user, 'profile', None)

        return Response({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'full_name': profile.full_name if profile else '',
            'target_role': profile.target_role if profile else '',
            'experience_level': profile.experience_level if profile else '',
            'learning_goal': profile.learning_goal if profile else '',
        })


class UserProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        profile, created = UserProfile.objects.get_or_create(
            user=request.user
        )

        serializer = UserProfileSerializer(profile)

        return Response(serializer.data)

    def patch(self, request):
        profile, created = UserProfile.objects.get_or_create(
            user=request.user
        )

        serializer = UserProfileSerializer(
            profile,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)



class RevocationAwareTokenRefreshSerializer(TokenRefreshSerializer):

    def validate(self, attrs):
        try:
            token = RefreshToken(attrs['refresh'])

            token_jti = str(token['jti'])
            user_id = token['user_id']

        except (TokenError, KeyError):
            raise serializers.ValidationError({
                'refresh': 'Invalid or expired refresh token.'
            })

        # Keep all checks and token generation inside one transaction.
        with transaction.atomic():
            try:
                user = User.objects.select_for_update().get(pk=user_id)

            except (User.DoesNotExist, ValueError, TypeError):
                raise serializers.ValidationError({
                    'refresh': 'The account associated with this token does not exist.'
                })

            revoked_token = RevokedRefreshToken.objects.filter(
                jti=token_jti
            ).first()

            if revoked_token:
                raise serializers.ValidationError({
                    'refresh': 'This refresh token has been revoked. Please log in again.'
                })

            if not user.is_active:
                raise serializers.ValidationError({
                    'refresh': 'This account is inactive. Please contact support.'
                })

            # Generate the access token before releasing the user-row lock.
            return super().validate(attrs)



class CustomTokenRefreshView(TokenRefreshView):
    serializer_class = RevocationAwareTokenRefreshSerializer



class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        raw_token = request.data.get('refresh')

        if not raw_token:
            return Response(
                {'detail': 'Refresh token is required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            token = RefreshToken(raw_token)
            token_user_id = str(token['user_id'])
            token_jti = str(token['jti'])

        except (TokenError, KeyError):
            return Response(
                {'detail': 'Invalid or expired refresh token.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # A user can revoke only their own refresh token.
        if token_user_id != str(request.user.pk):
            return Response(
                {'detail': 'You cannot revoke another user token.'},
                status=status.HTTP_403_FORBIDDEN
            )

        with transaction.atomic():
            # Use the same user-row lock as the refresh operation.
            try:
                locked_user = User.objects.select_for_update().get(
                    pk=request.user.pk
                )
            except User.DoesNotExist:
                return Response(
                    {'detail': 'Account not found.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            existing_record = RevokedRefreshToken.objects.select_for_update().filter(
                jti=token_jti
            ).first()

            if existing_record:
                if existing_record.user_id != locked_user.pk:
                    return Response(
                        {'detail': 'Token ownership verification failed.'},
                        status=status.HTTP_403_FORBIDDEN
                    )

            else:
                expires_at = datetime.fromtimestamp(
                    int(token['exp']),
                    tz=datetime_timezone.utc
                )

                try:
                    # Nested transaction creates a savepoint.
                    with transaction.atomic():
                        RevokedRefreshToken.objects.create(
                            user=locked_user,
                            jti=token_jti,
                            expires_at=expires_at
                        )

                except IntegrityError:
                    existing_record = RevokedRefreshToken.objects.filter(
                        jti=token_jti
                    ).first()

                    if (
                        not existing_record
                        or existing_record.user_id != locked_user.pk
                    ):
                        return Response(
                            {'detail': 'Token revocation failed.'},
                            status=status.HTTP_409_CONFLICT
                        )

        return Response(
            {'detail': 'Logout successful. Refresh token revoked.'},
            status=status.HTTP_200_OK
        )
