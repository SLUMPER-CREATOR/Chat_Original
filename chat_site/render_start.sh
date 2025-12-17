#!/usr/bin/env bash
# Скрипт запуска для Render

set -o errexit  # Остановить при ошибке

echo "🚀 Запуск Django Chat App..."

# Установка переменных окружения
export DJANGO_SETTINGS_MODULE=chat_site.settings
export PYTHONPATH=/opt/render/project/src:$PYTHONPATH

# Проверка переменных
echo "📋 Проверка переменных окружения..."
echo "PORT: ${PORT:-не установлен}"
echo "DJANGO_SETTINGS_MODULE: ${DJANGO_SETTINGS_MODULE}"

# Применение миграций при запуске
echo "🗄️ Применение миграций..."
python manage.py migrate --noinput || echo "Миграции не применены, продолжаем..."

# Сбор статических файлов (на всякий случай)
echo "📁 Проверка статических файлов..."
python manage.py collectstatic --noinput || echo "Статические файлы не собраны, продолжаем..."

# Запуск сервера с Daphne для поддержки WebSocket
echo "🌐 Запуск Daphne сервера..."
echo "Команда: daphne -b 0.0.0.0 -p ${PORT} chat_site.asgi:application"

exec daphne -b 0.0.0.0 -p ${PORT} chat_site.asgi:application

