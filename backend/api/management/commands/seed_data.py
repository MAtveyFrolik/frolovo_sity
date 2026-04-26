from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from api.models import AppealCategory, Appeal, AppealStatusLog, Notification

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed database with initial data: categories, statuses, users, sample appeals'

    def handle(self, *args, **options):
        self.stdout.write('Начинаем заполнение базы данных...')

        # ─── Categories ─────────────────────────────────────────
        categories_data = [
            ('ЖКХ', 'Жилищно-коммунальное хозяйство: водоснабжение, отопление, электричество'),
            ('Благоустройство', 'Содержание дорог, тротуаров, озеленение, освещение'),
            ('Транспорт', 'Общественный транспорт, парковки, дорожные знаки'),
            ('Образование', 'Школы, детские сады, дополнительное образование'),
            ('Здравоохранение', 'Поликлиники, больницы, медицинское обслуживание'),
            ('Культура и спорт', 'Учреждения культуры, спортивные объекты, мероприятия'),
            ('Социальная защита', 'Социальные услуги, льготы, пособия'),
            ('Строительство', 'Градостроительство, архитектура, земельные вопросы'),
            ('Экология', 'Охрана окружающей среды, вывоз мусора, зелёные зоны'),
            ('Другое', 'Иные вопросы, не вошедшие в основные категории'),
        ]

        for name, desc in categories_data:
            AppealCategory.objects.get_or_create(name=name, defaults={'description': desc})
        self.stdout.write(self.style.SUCCESS(f'  Создано {len(categories_data)} категорий'))

        # ─── Admin User ─────────────────────────────────────────
        admin_user, created = User.objects.get_or_create(
            email='admin@frolovo.ru',
            defaults={
                'full_name': 'Администратор Системы',
                'phone': '+7(844)241-00-01',
                'role': 'admin',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write(self.style.SUCCESS('  Создан admin: admin@frolovo.ru / admin123'))

        # ─── Moderator User ─────────────────────────────────────
        mod_user, created = User.objects.get_or_create(
            email='moderator@frolovo.ru',
            defaults={
                'full_name': 'Волков Игорь Сергеевич',
                'phone': '+7(844)241-00-02',
                'role': 'moderator',
            }
        )
        if created:
            mod_user.set_password('moderator123')
            mod_user.save()
            self.stdout.write(self.style.SUCCESS('  Создан moderator: moderator@frolovo.ru / moderator123'))

        # ─── Regular User ───────────────────────────────────────
        citizen_user, created = User.objects.get_or_create(
            email='citizen@frolovo.ru',
            defaults={
                'full_name': 'Иванов Иван Иванович',
                'phone': '+7(900)123-45-67',
                'role': 'citizen',
            }
        )
        if created:
            citizen_user.set_password('citizen123')
            citizen_user.save()
            self.stdout.write(self.style.SUCCESS('  Создан citizen: citizen@frolovo.ru / citizen123'))

        # ─── Sample Appeals ─────────────────────────────────────
        if Appeal.objects.count() == 0:
            cat_zhkh = AppealCategory.objects.get(name='ЖКХ')
            cat_blag = AppealCategory.objects.get(name='Благоустройство')
            cat_trans = AppealCategory.objects.get(name='Транспорт')

            appeals_data = [
                {
                    'user': citizen_user,
                    'category': cat_zhkh,
                    'title': 'Отсутствие горячей воды по ул. Ленина, д. 42',
                    'content': 'Уже 3 дня нет горячей воды. Просим разобраться с ситуацией и восстановить водоснабжение.',
                    'status': 'in_progress',
                    'assigned_to': mod_user,
                },
                {
                    'user': citizen_user,
                    'category': cat_blag,
                    'title': 'Яма на дороге по ул. Советская, д. 15',
                    'content': 'Возле дома №15 большая яма, опасно для пешеходов и автомобилей.',
                    'status': 'new',
                },
                {
                    'user': citizen_user,
                    'category': cat_trans,
                    'title': 'Нет автобусного маршрута до нового микрорайона',
                    'content': 'В новом микрорайоне нет автобусного маршрута. Просим рассмотреть возможность запуска маршрута.',
                    'status': 'under_review',
                },
                {
                    'user': citizen_user,
                    'category': cat_zhkh,
                    'title': 'Протекает крыша в подъезде №2, ул. Народная, д. 8',
                    'content': 'При дожде протекает крыша, вода стекает по стенам подъезда.',
                    'status': 'completed',
                    'response_text': 'Ремонт кровли выполнен 15.10.2024. Протечка устранена.',
                },
                {
                    'user': citizen_user,
                    'category': cat_blag,
                    'title': 'Не работает уличное освещение на ул. Пушкина',
                    'content': 'На участке от д.10 до д.20 по ул. Пушкина не работают фонари уличного освещения.',
                    'status': 'new',
                },
            ]

            for data in appeals_data:
                appeal = Appeal.objects.create(**data)
                AppealStatusLog.objects.create(
                    appeal=appeal,
                    old_status='',
                    new_status=appeal.status,
                    changed_by=admin_user,
                    comment='Начальный статус'
                )

            self.stdout.write(self.style.SUCCESS(f'  Создано {len(appeals_data)} примеров обращений'))

        self.stdout.write(self.style.SUCCESS('База данных успешно заполнена!'))
