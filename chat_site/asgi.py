# chat_site/asgi.py
import os
import django
from django.core.asgi import get_asgi_application

# Устанавливаем настройки Django перед импортом других модулей
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chat_site.settings')
django.setup()

# Теперь импортируем модули, которые зависят от Django
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
import chat.routing

# Получаем ASGI приложение Django
django_asgi_app = get_asgi_application()

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(
        URLRouter(
            chat.routing.websocket_urlpatterns
        )
    ),
})