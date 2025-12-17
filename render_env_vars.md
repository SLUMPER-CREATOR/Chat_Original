# Переменные окружения для Render

Скопируйте эти переменные в настройки вашего веб-сервиса на Render:

## Обязательные переменные:

```
DEBUG=False
SECRET_KEY=django-insecure-generate-new-secret-key-for-production-use
ALLOWED_HOSTS=your-app-name.onrender.com
```

## Опциональные переменные:

```
ADMIN_EMAIL=admin@yourdomain.com
ADMIN_PASSWORD=secure-admin-password-change-this
WEB_CONCURRENCY=4
PORT=10000
```

## База данных (автоматически заполняется Render):

```
DATABASE_URL=postgres://username:password@hostname:port/database_name
```

## Как добавить переменные в Render:

1. Зайдите в настройки вашего веб-сервиса
2. Перейдите в раздел "Environment"
3. Нажмите "Add Environment Variable"
4. Добавьте каждую переменную по очереди

## Генерация SECRET_KEY:

Используйте этот Python код для генерации нового SECRET_KEY:

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Или онлайн генератор: https://djecrety.ir/