from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import (
    AppealCategory, Appeal, Attachment,
    AppealStatusLog, Notification, Message
)

User = get_user_model()


# ─── User Serializers ───────────────────────────────────────────────

class UserRegisterSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""

    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'email', 'password', 'full_name', 'phone']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserSerializer(serializers.ModelSerializer):
    """Serializer for user profile."""

    class Meta:
        model = User
        fields = ['id', 'email', 'full_name', 'phone', 'role', 'date_joined']
        read_only_fields = ['id', 'email', 'role', 'date_joined']


class UserShortSerializer(serializers.ModelSerializer):
    """Short user representation for nested use."""

    class Meta:
        model = User
        fields = ['id', 'full_name', 'email', 'role']


# ─── Category Serializer ────────────────────────────────────────────

class AppealCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = AppealCategory
        fields = ['id', 'name', 'description']


# ─── Attachment Serializer ───────────────────────────────────────────

class AttachmentSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Attachment
        fields = ['id', 'file_name', 'file_url', 'uploaded_at']

    def get_file_url(self, obj):
        request = self.context.get('request')
        if obj.file and request:
            return request.build_absolute_uri(obj.file.url)
        return None


# ─── Status Log Serializer ──────────────────────────────────────────

class AppealStatusLogSerializer(serializers.ModelSerializer):
    changed_by_name = serializers.CharField(source='changed_by.full_name', read_only=True, default='')

    class Meta:
        model = AppealStatusLog
        fields = ['id', 'old_status', 'new_status', 'changed_by', 'changed_by_name', 'comment', 'created_at']
        read_only_fields = ['id', 'created_at']


# ─── Message Serializer ─────────────────────────────────────────────

class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.CharField(source='sender.full_name', read_only=True, default='')
    sender_role = serializers.CharField(source='sender.role', read_only=True, default='')

    class Meta:
        model = Message
        fields = ['id', 'appeal', 'sender', 'sender_name', 'sender_role', 'content', 'created_at']
        read_only_fields = ['id', 'sender', 'created_at']


# ─── Notification Serializer ────────────────────────────────────────

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'appeal', 'message', 'is_read', 'created_at']
        read_only_fields = ['id', 'created_at']


# ─── Appeal Serializers ─────────────────────────────────────────────

class AppealListSerializer(serializers.ModelSerializer):
    """Serializer for appeal list view."""

    category_name = serializers.CharField(source='category.name', read_only=True, default='')
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    user_name = serializers.SerializerMethodField()
    attachments_count = serializers.SerializerMethodField()

    class Meta:
        model = Appeal
        fields = [
            'id', 'title', 'status', 'status_display',
            'category', 'category_name',
            'user_name', 'attachments_count',
            'created_at', 'updated_at'
        ]

    def get_user_name(self, obj):
        if obj.user:
            return obj.user.full_name or obj.user.email
        return obj.author_name or 'Гость'

    def get_attachments_count(self, obj):
        return obj.attachments.count()


class AppealDetailSerializer(serializers.ModelSerializer):
    """Serializer for appeal detail view."""

    category_name = serializers.CharField(source='category.name', read_only=True, default='')
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    user_name = serializers.SerializerMethodField()
    assigned_to_name = serializers.SerializerMethodField()
    attachments = AttachmentSerializer(many=True, read_only=True)
    status_logs = AppealStatusLogSerializer(many=True, read_only=True)
    messages = MessageSerializer(many=True, read_only=True)

    class Meta:
        model = Appeal
        fields = [
            'id', 'title', 'content', 'status', 'status_display',
            'category', 'category_name',
            'response_text', 'responded_at',
            'user', 'user_name',
            'author_name', 'author_email', 'author_phone',
            'assigned_to', 'assigned_to_name',
            'attachments', 'status_logs', 'messages',
            'created_at', 'updated_at',
            'can_be_withdrawn', 'can_be_edited'
        ]

    def get_user_name(self, obj):
        if obj.user:
            return obj.user.full_name or obj.user.email
        return obj.author_name or 'Гость'

    def get_assigned_to_name(self, obj):
        if obj.assigned_to:
            return obj.assigned_to.full_name or obj.assigned_to.email
        return None


class AppealCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating appeals."""

    files = serializers.ListField(
        child=serializers.FileField(), required=False, write_only=True
    )

    class Meta:
        model = Appeal
        fields = [
            'title', 'content', 'category',
            'author_name', 'author_email', 'author_phone',
            'files'
        ]

    def validate(self, data):
        request = self.context.get('request')
        if not request or not request.user.is_authenticated:
            # Guest - require contact fields
            if not data.get('author_name'):
                raise serializers.ValidationError({'author_name': 'ФИО обязательно для гостей'})
            if not data.get('author_email'):
                raise serializers.ValidationError({'author_email': 'Email обязателен для гостей'})
            if not data.get('author_phone'):
                raise serializers.ValidationError({'author_phone': 'Телефон обязателен для гостей'})
        return data

    def create(self, validated_data):
        files = validated_data.pop('files', [])
        request = self.context.get('request')

        if request and request.user.is_authenticated:
            validated_data['user'] = request.user
            if not validated_data.get('author_name'):
                validated_data['author_name'] = request.user.full_name
            if not validated_data.get('author_email'):
                validated_data['author_email'] = request.user.email
            if not validated_data.get('author_phone'):
                validated_data['author_phone'] = request.user.phone

        appeal = Appeal.objects.create(**validated_data)

        # Create attachments
        for f in files:
            Attachment.objects.create(
                appeal=appeal,
                file=f,
                file_name=f.name
            )

        # Create initial status log
        AppealStatusLog.objects.create(
            appeal=appeal,
            old_status='',
            new_status='new',
            changed_by=request.user if request and request.user.is_authenticated else None,
            comment='Обращение создано'
        )

        # Create notification if user is authenticated
        if appeal.user:
            Notification.objects.create(
                user=appeal.user,
                appeal=appeal,
                message=f'Ваше обращение "{appeal.title}" создано и ожидает рассмотрения.'
            )

        return appeal


class AppealStatusUpdateSerializer(serializers.Serializer):
    """Serializer for updating appeal status."""

    status = serializers.ChoiceField(choices=Appeal.STATUS_CHOICES)
    comment = serializers.CharField(required=False, allow_blank=True, default='')
    assigned_to = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), required=False, allow_null=True
    )


class AppealResponseSerializer(serializers.Serializer):
    """Serializer for adding official response to an appeal."""

    response_text = serializers.CharField()
    is_final = serializers.BooleanField(default=True)
