from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from .models import AppealCategory, Appeal

User = get_user_model()


class AuthTests(TestCase):
    """Tests for user registration and authentication."""

    def setUp(self):
        self.client = APIClient()
        self.register_url = '/api/register/'
        self.token_url = '/api/token/'

    def test_register_user(self):
        data = {
            'email': 'test@example.com',
            'password': 'testpass123',
            'full_name': 'Тестовый Пользователь',
            'phone': '+7(900)111-22-33'
        }
        response = self.client.post(self.register_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.first().email, 'test@example.com')

    def test_login_user(self):
        User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )
        data = {'email': 'test@example.com', 'password': 'testpass123'}
        response = self.client.post(self.token_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)


class AppealTests(TestCase):
    """Tests for appeal CRUD operations."""

    def setUp(self):
        self.client = APIClient()

        # Create category
        self.category = AppealCategory.objects.create(
            name='ЖКХ',
            description='Жилищно-коммунальное хозяйство'
        )

        # Create regular user
        self.user = User.objects.create_user(
            email='citizen@example.com',
            password='testpass123',
            full_name='Иванов Иван Иванович',
            phone='+7(900)111-22-33',
            role='citizen'
        )

        # Create moderator
        self.moderator = User.objects.create_user(
            email='moderator@example.com',
            password='testpass123',
            full_name='Модератор М. М.',
            role='moderator'
        )

        # Create admin
        self.admin = User.objects.create_user(
            email='admin@example.com',
            password='testpass123',
            full_name='Админ А. А.',
            role='admin',
            is_staff=True
        )

    def _get_token(self, email, password='testpass123'):
        response = self.client.post('/api/token/', {
            'email': email, 'password': password
        }, format='json')
        return response.data['access']

    def _auth_as(self, email):
        token = self._get_token(email)
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_create_appeal_authenticated(self):
        """Authenticated user can create an appeal."""
        self._auth_as('citizen@example.com')
        data = {
            'title': 'Яма на улице Ленина',
            'content': 'Возле дома №15 большая яма',
            'category': self.category.id
        }
        response = self.client.post('/api/appeals/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Appeal.objects.count(), 1)
        appeal = Appeal.objects.first()
        self.assertEqual(appeal.status, 'new')
        self.assertEqual(appeal.user, self.user)

    def test_create_appeal_guest(self):
        """Guest can create an appeal with contact info."""
        data = {
            'title': 'Яма на улице Ленина',
            'content': 'Возле дома №15 большая яма',
            'category': self.category.id,
            'author_name': 'Петров П. П.',
            'author_email': 'petrov@example.com',
            'author_phone': '+7(900)333-44-55'
        }
        response = self.client.post('/api/appeals/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        appeal = Appeal.objects.first()
        self.assertIsNone(appeal.user)
        self.assertEqual(appeal.author_name, 'Петров П. П.')

    def test_user_sees_only_own_appeals(self):
        """Regular user sees only their own appeals."""
        # Create appeals for different users
        Appeal.objects.create(
            user=self.user, title='Мое обращение',
            content='Текст', category=self.category
        )
        Appeal.objects.create(
            user=self.moderator, title='Чужое обращение',
            content='Текст', category=self.category
        )

        self._auth_as('citizen@example.com')
        response = self.client.get('/api/my-appeals/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)

    def test_moderator_changes_status(self):
        """Moderator can change appeal status."""
        appeal = Appeal.objects.create(
            user=self.user, title='Тест',
            content='Текст', category=self.category
        )

        self._auth_as('moderator@example.com')
        response = self.client.patch(
            f'/api/appeals/{appeal.id}/status/',
            {'status': 'under_review', 'comment': 'Принято в работу'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        appeal.refresh_from_db()
        self.assertEqual(appeal.status, 'under_review')

    def test_user_withdraws_appeal(self):
        """User can withdraw own appeal if status allows."""
        appeal = Appeal.objects.create(
            user=self.user, title='Тест',
            content='Текст', category=self.category,
            status='new'
        )

        self._auth_as('citizen@example.com')
        response = self.client.delete(f'/api/appeals/{appeal.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        appeal.refresh_from_db()
        self.assertEqual(appeal.status, 'withdrawn')

    def test_user_cannot_withdraw_in_progress(self):
        """User cannot withdraw appeal that is in progress."""
        appeal = Appeal.objects.create(
            user=self.user, title='Тест',
            content='Текст', category=self.category,
            status='in_progress'
        )

        self._auth_as('citizen@example.com')
        response = self.client.delete(f'/api/appeals/{appeal.id}/')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_unauthenticated_cannot_change_status(self):
        """Unauthenticated user cannot change appeal status."""
        appeal = Appeal.objects.create(
            user=self.user, title='Тест',
            content='Текст', category=self.category
        )

        response = self.client.patch(
            f'/api/appeals/{appeal.id}/status/',
            {'status': 'under_review'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_citizen_cannot_change_status(self):
        """Regular citizen cannot change appeal status."""
        appeal = Appeal.objects.create(
            user=self.user, title='Тест',
            content='Текст', category=self.category
        )

        self._auth_as('citizen@example.com')
        response = self.client.patch(
            f'/api/appeals/{appeal.id}/status/',
            {'status': 'under_review'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
