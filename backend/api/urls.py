from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

urlpatterns = [
    # Auth
    path('register/', views.RegisterView.as_view(), name='register'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', views.ProfileView.as_view(), name='profile'),

    # Categories
    path('categories/', views.CategoryListView.as_view(), name='category-list'),

    # Appeals
    path('appeals/', views.AppealListCreateView.as_view(), name='appeal-list-create'),
    path('my-appeals/', views.MyAppealsView.as_view(), name='my-appeals'),
    path('appeals/<int:pk>/', views.AppealDetailView.as_view(), name='appeal-detail'),
    path('appeals/<int:pk>/status/', views.AppealStatusUpdateView.as_view(), name='appeal-status-update'),
    path('appeals/<int:pk>/response/', views.AppealResponseView.as_view(), name='appeal-response'),
    path('appeals/<int:pk>/messages/', views.MessageListCreateView.as_view(), name='appeal-messages'),

    # Notifications
    path('notifications/', views.NotificationListView.as_view(), name='notification-list'),
    path('notifications/<int:pk>/read/', views.NotificationMarkReadView.as_view(), name='notification-read'),
    path('notifications/read-all/', views.mark_all_notifications_read, name='notification-read-all'),

    # Admin
    path('admin-stats/', views.admin_stats, name='admin-stats'),
]
