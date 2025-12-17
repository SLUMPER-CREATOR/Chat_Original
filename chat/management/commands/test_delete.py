from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from chat.models import Message
from django.test import Client
from django.urls import reverse
import json

class Command(BaseCommand):
    help = 'Тестирует функцию удаления сообщений'

    def handle(self, *args, **options):
        print("=== ТЕСТИРОВАНИЕ ФУНКЦИИ УДАЛЕНИЯ СООБЩЕНИЙ ===")
        
        try:
            # Проверяем URL-маршруты
            from django.urls import reverse
            print("Проверяем URL-маршруты...")
            
            try:
                url = reverse('delete_message', args=[1])
                print(f"✅ URL найден: {url}")
            except Exception as e:
                print(f"❌ Ошибка с URL: {e}")
                return
            
            # Создаем тестового пользователя
            user, created = User.objects.get_or_create(
                username='testuser',
                defaults={'email': 'test@example.com'}
            )
            if created:
                user.set_password('testpass')
                user.save()
                print("✅ Создан тестовый пользователь")
            else:
                print("✅ Тестовый пользователь уже существует")
            
            # Создаем тестовое сообщение
            message = Message.objects.create(
                user=user,
                content="Тестовое сообщение для удаления"
            )
            print(f"✅ Создано тестовое сообщение с ID: {message.id}")
            
            # Создаем клиент и логинимся
            client = Client()
            login_success = client.login(username='testuser', password='testpass')
            
            if not login_success:
                print("❌ Не удалось войти в систему")
                return
            
            print("✅ Успешно вошли в систему")
            
            # Тестируем удаление сообщения
            url = reverse('delete_message', args=[message.id])
            print(f"📍 URL для удаления: {url}")
            
            response = client.post(url, content_type='application/json')
            print(f"📊 Статус ответа: {response.status_code}")
            
            if response.status_code == 200:
                data = json.loads(response.content)
                print(f"📄 Ответ сервера: {data}")
                
                # Проверяем, что сообщение действительно удалено
                if not Message.objects.filter(id=message.id).exists():
                    print("✅ Сообщение успешно удалено!")
                else:
                    print("❌ Сообщение не было удалено")
            else:
                print(f"❌ Ошибка: {response.status_code}")
                print(f"📄 Содержимое ответа: {response.content.decode()}")
            
            # Очистка
            if Message.objects.filter(id=message.id).exists():
                message.delete()
                print("🧹 Тестовое сообщение удалено")
            
        except Exception as e:
            print(f"💥 Критическая ошибка: {e}")
            import traceback
            traceback.print_exc()
        
        print("=== ТЕСТ ЗАВЕРШЕН ===")