#!/usr/bin/env bash
# Скрипт сборки для Render

set -o errexit  # Остановить при ошибке

echo "🚀 Начинаем сборку Django Chat App..."

# Установка переменных окружения
export DJANGO_SETTINGS_MODULE=chat_site.settings
export PYTHONPATH=/opt/render/project/src:$PYTHONPATH

# Установка зависимостей
echo "📦 Установка зависимостей Python..."
pip install --upgrade pip
pip install -r requirements.txt

# Создание миграций (если нужно)
echo "🔄 Проверка миграций..."
python manage.py makemigrations --noinput || echo "Новые миграции не нужны"

# Сбор статических файлов
echo "📁 Сбор статических файлов..."
python manage.py collectstatic --noinput --clear

# Применение миграций
echo "🗄️ Применение миграций базы данных..."
python manage.py migrate --noinput

# Создание суперпользователя (если не существует)
echo "👤 Создание суперпользователя..."
python manage.py shell -c "
from django.contrib.auth.models import User
import os
try:
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            'admin', 
            os.environ.get('ADMIN_EMAIL', 'admin@example.com'), 
            os.environ.get('ADMIN_PASSWORD', 'admin123')
        )
        print('✅ Суперпользователь создан: admin')
    else:
        print('✅ Суперпользователь уже существует')
except Exception as e:
    print(f'⚠️ Ошибка создания суперпользователя: {e}')
" || echo "⚠️ Не удалось создать суперпользователя"

# Создание тестовых данных для демонстрации
echo "🎭 Создание тестовых данных..."
python manage.py create_leaderboard_data || echo "⚠️ Тестовые данные не созданы"

echo "✅ Сборка завершена!"

