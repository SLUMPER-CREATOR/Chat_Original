from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from chat.models import UserProfile, UserLike, Message
from django.db import models
import random

class Command(BaseCommand):
    help = 'Создает тестовые данные для таблицы лидеров'

    def handle(self, *args, **options):
        self.stdout.write("Создание тестовых данных для таблицы лидеров...")
        
        # Создаем тестовых пользователей, если их нет
        test_users = [
            ('alice', 'Alice Johnson', 'Люблю общаться и помогать другим!'),
            ('bob', 'Bob Smith', 'Разработчик и любитель технологий'),
            ('charlie', 'Charlie Brown', 'Музыкант и творческая личность'),
            ('diana', 'Diana Prince', 'Фотограф и путешественница'),
            ('eve', 'Eve Wilson', 'Студентка и будущий врач'),
            ('frank', 'Frank Miller', 'Писатель и блогер'),
            ('grace', 'Grace Lee', 'Дизайнер и художница'),
            ('henry', 'Henry Ford', 'Инженер и изобретатель'),
            ('iris', 'Iris Chen', 'Учительница и волонтер'),
            ('jack', 'Jack Ryan', 'Спортсмен и тренер'),
        ]
        
        users = []
        for username, full_name, bio in test_users:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    'first_name': full_name.split()[0],
                    'last_name': full_name.split()[1] if len(full_name.split()) > 1 else '',
                    'email': f'{username}@example.com'
                }
            )
            if created:
                user.set_password('testpass123')
                user.save()
                self.stdout.write(f"Создан пользователь: {username}")
            
            # Создаем профиль
            profile, created = UserProfile.objects.get_or_create(
                user=user,
                defaults={'bio': bio}
            )
            if created:
                self.stdout.write(f"Создан профиль для: {username}")
            
            users.append(user)
        
        # Создаем тестовые сообщения
        messages_data = [
            "Привет всем! Как дела?",
            "Отличная погода сегодня!",
            "Кто-нибудь смотрел новый фильм?",
            "Поделитесь интересными книгами",
            "Где лучше всего учить программирование?",
            "Какая ваша любимая музыка?",
            "Планы на выходные?",
            "Кто играет в настольные игры?",
            "Рекомендации по ресторанам?",
            "Интересные места для путешествий",
        ]
        
        for user in users:
            # Создаем случайное количество сообщений для каждого пользователя
            num_messages = random.randint(1, 5)
            for _ in range(num_messages):
                message_content = random.choice(messages_data)
                Message.objects.get_or_create(
                    user=user,
                    content=message_content
                )
        
        self.stdout.write(f"Создано сообщений: {Message.objects.count()}")
        
        # Создаем лайки между пользователями
        self.stdout.write("Создание лайков...")
        
        # Удаляем существующие лайки для чистоты эксперимента
        UserLike.objects.all().delete()
        
        # Создаем случайные лайки
        for user in users:
            # Каждый пользователь лайкает случайное количество других пользователей
            num_likes_to_give = random.randint(0, len(users) - 1)
            other_users = [u for u in users if u != user]
            liked_users = random.sample(other_users, num_likes_to_give)
            
            for liked_user in liked_users:
                UserLike.objects.get_or_create(
                    from_user=user,
                    to_user=liked_user
                )
        
        # Статистика
        total_likes = UserLike.objects.count()
        self.stdout.write(f"Создано лайков: {total_likes}")
        
        # Показываем топ-5 пользователей по лайкам
        self.stdout.write("\nТоп-5 пользователей по полученным лайкам:")
        top_users = User.objects.annotate(
            likes_count=models.Count('received_likes')
        ).order_by('-likes_count')[:5]
        
        for i, user in enumerate(top_users, 1):
            likes_received = user.received_likes.count()
            likes_given = user.given_likes.count()
            self.stdout.write(f"{i}. {user.username}: {likes_received} получено, {likes_given} поставлено")
        
        self.stdout.write(self.style.SUCCESS("\nТестовые данные созданы успешно!"))
        self.stdout.write("Теперь вы можете перейти на /leaderboard/ для просмотра таблицы лидеров")