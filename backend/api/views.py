from django.utils import timezone
from rest_framework import generics, status, viewsets, permissions
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.contrib.auth import get_user_model
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import (
    AppealCategory, Appeal, Attachment,
    AppealStatusLog, Notification, Message
)
from .serializers import (
    UserRegisterSerializer, UserSerializer,
    AppealCategorySerializer,
    AppealListSerializer, AppealDetailSerializer,
    AppealCreateSerializer, AppealStatusUpdateSerializer,
    AppealResponseSerializer, AttachmentSerializer,
    AppealStatusLogSerializer, NotificationSerializer,
    MessageSerializer
)
from .permissions import IsAdminOrModerator, IsOwnerOrAdmin
from .filters import AppealFilter

User = get_user_model()


# ─── Auth Views ──────────────────────────────────────────────────────

class RegisterView(generics.CreateAPIView):
    """Register a new user."""

    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({
            'id': user.id,
            'email': user.email,
            'full_name': user.full_name,
            'message': 'Регистрация прошла успешно'
        }, status=status.HTTP_201_CREATED)


class ProfileView(generics.RetrieveUpdateAPIView):
    """Get or update current user profile."""

    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


# ─── Category Views ─────────────────────────────────────────────────

class CategoryListView(generics.ListAPIView):
    """List all appeal categories."""

    queryset = AppealCategory.objects.all()
    serializer_class = AppealCategorySerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = None


# ─── Appeal Views ────────────────────────────────────────────────────

class AppealListCreateView(generics.ListCreateAPIView):
    """
    GET: List appeals (admin/moderator sees all, user sees own).
    POST: Create a new appeal.
    """

    parser_classes = [MultiPartParser, FormParser, JSONParser]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = AppealFilter
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'updated_at', 'status']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return AppealCreateSerializer
        return AppealListSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated and (user.role in ('admin', 'moderator') or user.is_staff):
            return Appeal.objects.all()
        if user.is_authenticated:
            return Appeal.objects.filter(user=user)
        return Appeal.objects.none()

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        appeal = serializer.save()

        # Handle file uploads from multipart form
        files = request.FILES.getlist('files')
        for f in files:
            Attachment.objects.create(
                appeal=appeal,
                file=f,
                file_name=f.name
            )

        detail_serializer = AppealDetailSerializer(appeal, context={'request': request})
        return Response(detail_serializer.data, status=status.HTTP_201_CREATED)


class MyAppealsView(generics.ListAPIView):
    """List current user's appeals."""

    serializer_class = AppealListSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = AppealFilter
    search_fields = ['title', 'content']
    ordering_fields = ['created_at', 'updated_at', 'status']

    def get_queryset(self):
        return Appeal.objects.filter(user=self.request.user)


class AppealDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: View appeal details.
    PUT/PATCH: Edit appeal (owner only, if status allows).
    DELETE: Withdraw/delete appeal.
    """

    serializer_class = AppealDetailSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrAdmin]

    def get_queryset(self):
        user = self.request.user
        if user.role in ('admin', 'moderator') or user.is_staff:
            return Appeal.objects.all()
        return Appeal.objects.filter(user=user)

    def destroy(self, request, *args, **kwargs):
        appeal = self.get_object()
        user = request.user

        # Admin can delete anything
        if user.is_staff or user.role == 'admin':
            appeal.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)

        # User can only withdraw if status allows
        if appeal.user != user:
            return Response(
                {'detail': 'Вы не можете удалить чужое обращение'},
                status=status.HTTP_403_FORBIDDEN
            )

        if not appeal.can_be_withdrawn:
            return Response(
                {'detail': 'Обращение уже передано в работу и не может быть отозвано'},
                status=status.HTTP_400_BAD_REQUEST
            )

        old_status = appeal.status
        appeal.status = 'withdrawn'
        appeal.save()

        AppealStatusLog.objects.create(
            appeal=appeal,
            old_status=old_status,
            new_status='withdrawn',
            changed_by=user,
            comment='Отозвано пользователем'
        )

        return Response(
            {'detail': 'Обращение отозвано'},
            status=status.HTTP_200_OK
        )


class AppealStatusUpdateView(generics.UpdateAPIView):
    """Update appeal status (admin/moderator only)."""

    queryset = Appeal.objects.all()
    serializer_class = AppealStatusUpdateSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrModerator]

    def update(self, request, *args, **kwargs):
        appeal = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        old_status = appeal.status
        new_status = serializer.validated_data['status']
        comment = serializer.validated_data.get('comment', '')
        assigned_to = serializer.validated_data.get('assigned_to')

        appeal.status = new_status

        if assigned_to:
            appeal.assigned_to = assigned_to

        if new_status == 'completed':
            appeal.responded_at = timezone.now()

        appeal.save()

        # Log status change
        AppealStatusLog.objects.create(
            appeal=appeal,
            old_status=old_status,
            new_status=new_status,
            changed_by=request.user,
            comment=comment
        )

        # Notify the appeal owner
        if appeal.user:
            status_display = dict(Appeal.STATUS_CHOICES).get(new_status, new_status)
            Notification.objects.create(
                user=appeal.user,
                appeal=appeal,
                message=f'Статус вашего обращения "{appeal.title}" изменён на "{status_display}".'
            )

        detail_serializer = AppealDetailSerializer(appeal, context={'request': request})
        return Response(detail_serializer.data)

    def partial_update(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)


class AppealResponseView(generics.CreateAPIView):
    """Add official response to an appeal (admin/moderator only)."""

    queryset = Appeal.objects.all()
    serializer_class = AppealResponseSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrModerator]

    def create(self, request, *args, **kwargs):
        appeal = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        appeal.response_text = serializer.validated_data['response_text']
        appeal.responded_at = timezone.now()

        is_final = serializer.validated_data.get('is_final', True)
        old_status = appeal.status

        if is_final:
            appeal.status = 'completed'
        else:
            if appeal.status not in ('in_progress', 'completed'):
                appeal.status = 'in_progress'

        appeal.save()

        # Log status change if it changed
        if appeal.status != old_status:
            AppealStatusLog.objects.create(
                appeal=appeal,
                old_status=old_status,
                new_status=appeal.status,
                changed_by=request.user,
                comment=f'Официальный ответ: {appeal.response_text[:100]}'
            )

        # Notify user
        if appeal.user:
            Notification.objects.create(
                user=appeal.user,
                appeal=appeal,
                message=f'На ваше обращение "{appeal.title}" получен официальный ответ.'
            )

        detail_serializer = AppealDetailSerializer(appeal, context={'request': request})
        return Response(detail_serializer.data)

    def get_object(self):
        return generics.get_object_or_404(Appeal, pk=self.kwargs['pk'])


# ─── Message Views ──────────────────────────────────────────────────

class MessageListCreateView(generics.ListCreateAPIView):
    """List and create messages for an appeal."""

    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        appeal_id = self.kwargs['pk']
        user = self.request.user

        # Admin/moderator can see all messages
        if user.role in ('admin', 'moderator') or user.is_staff:
            return Message.objects.filter(appeal_id=appeal_id)

        # User can only see messages of their own appeals
        return Message.objects.filter(appeal_id=appeal_id, appeal__user=user)

    def perform_create(self, serializer):
        appeal_id = self.kwargs['pk']
        appeal = generics.get_object_or_404(Appeal, pk=appeal_id)

        # Check permission
        user = self.request.user
        if appeal.user != user and user.role not in ('admin', 'moderator') and not user.is_staff:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied('Вы не можете писать в это обращение')

        serializer.save(sender=user, appeal=appeal)


# ─── Notification Views ─────────────────────────────────────────────

class NotificationListView(generics.ListAPIView):
    """List current user's notifications."""

    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


class NotificationMarkReadView(generics.UpdateAPIView):
    """Mark a notification as read."""

    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)

    def update(self, request, *args, **kwargs):
        notification = self.get_object()
        notification.is_read = True
        notification.save()
        return Response({'detail': 'Уведомление прочитано'})


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def mark_all_notifications_read(request):
    """Mark all notifications as read."""
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return Response({'detail': 'Все уведомления прочитаны'})


# ─── Admin Stats View ───────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated, IsAdminOrModerator])
def admin_stats(request):
    """Get admin dashboard statistics."""
    total = Appeal.objects.count()
    by_status = {}
    for choice_value, choice_label in Appeal.STATUS_CHOICES:
        by_status[choice_value] = Appeal.objects.filter(status=choice_value).count()

    return Response({
        'total_appeals': total,
        'by_status': by_status,
        'total_users': User.objects.count(),
        'total_categories': AppealCategory.objects.count(),
    })
