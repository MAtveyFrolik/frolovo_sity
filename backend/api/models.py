from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class UserManager(BaseUserManager):
    """Custom user manager that uses email as the unique identifier."""

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email обязателен')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    """Custom user model with email authentication and roles."""

    ROLE_CHOICES = [
        ('citizen', 'Гражданин'),
        ('moderator', 'Модератор обращений'),
        ('admin', 'Администратор'),
        ('editor', 'Редактор контента'),
        ('org_representative', 'Представитель организации'),
    ]

    username = None
    email = models.EmailField('Email', unique=True)
    full_name = models.CharField('ФИО', max_length=200, blank=True)
    phone = models.CharField('Телефон', max_length=20, blank=True)
    role = models.CharField('Роль', max_length=20, choices=ROLE_CHOICES, default='citizen')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.full_name or self.email

    @property
    def is_admin_or_moderator(self):
        return self.role in ('admin', 'moderator') or self.is_staff


class AppealCategory(models.Model):
    """Categories for citizen appeals."""

    name = models.CharField('Название', max_length=100, unique=True)
    description = models.TextField('Описание', blank=True)

    class Meta:
        verbose_name = 'Категория обращений'
        verbose_name_plural = 'Категории обращений'
        ordering = ['name']

    def __str__(self):
        return self.name


class Appeal(models.Model):
    """Citizen appeal - main business entity."""

    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('under_review', 'На рассмотрении'),
        ('needs_clarification', 'Требуется уточнение'),
        ('in_progress', 'В работе у исполнителя'),
        ('response_prepared', 'Подготовлен ответ'),
        ('completed', 'Закрыто'),
        ('rejected', 'Отклонено'),
        ('withdrawn', 'Отозвано пользователем'),
    ]

    user = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='appeals', verbose_name='Пользователь'
    )
    category = models.ForeignKey(
        AppealCategory, on_delete=models.SET_NULL, null=True,
        related_name='appeals', verbose_name='Категория'
    )
    status = models.CharField(
        'Статус', max_length=25, choices=STATUS_CHOICES, default='new'
    )
    title = models.CharField('Тема обращения', max_length=300)
    content = models.TextField('Текст обращения')
    response_text = models.TextField('Ответ администрации', blank=True)
    responded_at = models.DateTimeField('Дата ответа', null=True, blank=True)

    # Fields for guest (unauthenticated) appeals
    author_name = models.CharField('ФИО автора (гость)', max_length=200, blank=True)
    author_email = models.EmailField('Email автора (гость)', blank=True)
    author_phone = models.CharField('Телефон автора (гость)', max_length=20, blank=True)

    # Assignment
    assigned_to = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='assigned_appeals', verbose_name='Исполнитель'
    )

    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Обращение'
        verbose_name_plural = 'Обращения'
        ordering = ['-created_at']

    def __str__(self):
        return f"#{self.pk} — {self.title}"

    @property
    def can_be_withdrawn(self):
        """User can withdraw only if status is new or under_review."""
        return self.status in ('new', 'under_review')

    @property
    def can_be_edited(self):
        """User can edit only before status is in_progress."""
        return self.status in ('new', 'under_review', 'needs_clarification')


class Attachment(models.Model):
    """File attachments for appeals."""

    appeal = models.ForeignKey(
        Appeal, on_delete=models.CASCADE,
        related_name='attachments', verbose_name='Обращение'
    )
    file = models.FileField('Файл', upload_to='attachments/%Y/%m/')
    file_name = models.CharField('Имя файла', max_length=255)
    uploaded_at = models.DateTimeField('Дата загрузки', auto_now_add=True)

    class Meta:
        verbose_name = 'Вложение'
        verbose_name_plural = 'Вложения'

    def __str__(self):
        return self.file_name


class AppealStatusLog(models.Model):
    """History of appeal status changes."""

    appeal = models.ForeignKey(
        Appeal, on_delete=models.CASCADE,
        related_name='status_logs', verbose_name='Обращение'
    )
    old_status = models.CharField('Старый статус', max_length=25, blank=True)
    new_status = models.CharField('Новый статус', max_length=25)
    changed_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True,
        verbose_name='Изменил'
    )
    comment = models.TextField('Комментарий', blank=True)
    created_at = models.DateTimeField('Дата изменения', auto_now_add=True)

    class Meta:
        verbose_name = 'Журнал статусов'
        verbose_name_plural = 'Журнал статусов'
        ordering = ['-created_at']

    def __str__(self):
        return f"#{self.appeal_id}: {self.old_status} → {self.new_status}"


class Notification(models.Model):
    """User notifications about appeal status changes."""

    user = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name='notifications', verbose_name='Пользователь'
    )
    appeal = models.ForeignKey(
        Appeal, on_delete=models.CASCADE, null=True, blank=True,
        related_name='notifications', verbose_name='Обращение'
    )
    message = models.TextField('Сообщение')
    is_read = models.BooleanField('Прочитано', default=False)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    class Meta:
        verbose_name = 'Уведомление'
        verbose_name_plural = 'Уведомления'
        ordering = ['-created_at']

    def __str__(self):
        return f"Уведомление для {self.user}: {self.message[:50]}"


class Message(models.Model):
    """Messages/comments within an appeal thread."""

    appeal = models.ForeignKey(
        Appeal, on_delete=models.CASCADE,
        related_name='messages', verbose_name='Обращение'
    )
    sender = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True,
        related_name='sent_messages', verbose_name='Отправитель'
    )
    content = models.TextField('Сообщение')
    created_at = models.DateTimeField('Дата отправки', auto_now_add=True)

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['created_at']

    def __str__(self):
        return f"Сообщение от {self.sender} по обращению #{self.appeal_id}"
