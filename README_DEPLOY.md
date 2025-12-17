# 🚀 Django Chat App - Деплой на Render

Полнофункциональное чат-приложение с поддержкой WebSocket, лайков, групп и таблицы лидеров.

## ✨ Возможности

- 💬 **Общий чат** в реальном времени
- 👥 **Групповые чаты** с ролями (админ, модератор, участник)
- 🔒 **Приватные сообщения** между пользователями
- ❤️ **Система лайков** пользователей
- 🏆 **Таблица лидеров** по лайкам
- 🗑️ **Удаление сообщений** и групп
- 📱 **Адаптивный дизайн** для всех устройств
- 🔐 **Система авторизации** Django

## 🛠️ Технологии

- **Backend:** Django 5.1.4, Django Channels, WebSocket
- **Frontend:** HTML, CSS (Tailwind), JavaScript
- **База данных:** PostgreSQL (продакшен), SQLite (разработка)
- **Деплой:** Render, Daphne ASGI сервер

## 📋 Быстрый деплой на Render

### 1. Подготовка репозитория

```bash
# Клонируйте или загрузите проект
git clone <your-repo-url>
cd django-chat-app

# Убедитесь, что все файлы на месте
ls -la
```

### 2. Создание сервиса на Render

1. **Зайдите на [render.com](https://render.com)** и войдите в аккаунт
2. **Нажмите "New +"** → **"Web Service"**
3. **Подключите GitHub репозиторий** с вашим проектом
4. **Заполните настройки:**

   ```
   Name: django-chat-app
   Environment: Python 3
   Build Command: ./chat_site/render_build.sh
   Start Command: ./chat_site/render_start.sh
   ```

### 3. Переменные окружения

Добавьте в Render следующие переменные:

```env
DEBUG=False
SECRET_KEY=your-super-secret-key-here-generate-new-one
ALLOWED_HOSTS=your-app-name.onrender.com
ADMIN_EMAIL=admin@yourdomain.com
ADMIN_PASSWORD=secure-admin-password
WEB_CONCURRENCY=4
```

### 4. База данных PostgreSQL

1. **Создайте PostgreSQL сервис** на Render:
   - New + → PostgreSQL
   - Name: django-chat-db
   - Plan: Free

2. **Подключите к веб-сервису:**
   - Скопируйте Internal Database URL
   - Добавьте как переменную `DATABASE_URL`

### 5. Деплой

1. **Нажмите "Create Web Service"**
2. **Дождитесь сборки** (5-10 минут)
3. **Проверьте логи** на наличие ошибок

## 🎯 После деплоя

### Доступ к админке
```
URL: https://your-app.onrender.com/admin/
Логин: admin
Пароль: тот что указали в ADMIN_PASSWORD
```

### Тестовые данные
Автоматически создаются:
- 10 тестовых пользователей (alice, bob, charlie, и т.д.)
- Тестовые сообщения и лайки
- Данные для таблицы лидеров

### Основные URL
```
Главная страница: https://your-app.onrender.com/
Общий чат: https://your-app.onrender.com/chat/
Группы: https://your-app.onrender.com/chat/groups/
Приватные чаты: https://your-app.onrender.com/chat/private/
Таблица лидеров: https://your-app.onrender.com/chat/leaderboard/
```

## 🔧 Локальная разработка

```bash
# Установка зависимостей
pip install -r requirements.txt

# Миграции
python manage.py migrate

# Создание суперпользователя
python manage.py createsuperuser

# Тестовые данные
python manage.py create_leaderboard_data

# Запуск сервера
python manage.py runserver
```

## 📁 Структура проекта

```
django-chat-app/
├── chat/                          # Основное приложение
│   ├── models.py                  # Модели (User, Message, Group, etc.)
│   ├── views.py                   # Представления и API
│   ├── consumers.py               # WebSocket обработчики
│   ├── routing.py                 # WebSocket маршруты
│   └── management/commands/       # Команды управления
├── chat_site/                     # Настройки проекта
│   ├── settings.py               # Конфигурация Django
│   ├── asgi.py                   # ASGI конфигурация
│   ├── render_build.sh           # Скрипт сборки
│   └── render_start.sh           # Скрипт запуска
├── templates/                     # HTML шаблоны
├── static/                        # Статические файлы
├── requirements.txt               # Python зависимости
├── render.yaml                    # Конфигурация Render
└── Procfile                       # Альтернативный запуск
```

## 🐛 Решение проблем

### WebSocket не работает
- Убедитесь, что используется `daphne` вместо `gunicorn`
- Проверьте настройки `ASGI_APPLICATION` в settings.py

### Статические файлы не загружаются
- Проверьте выполнение `collectstatic` в логах сборки
- Убедитесь, что `whitenoise` установлен

### База данных не подключается
- Проверьте переменную `DATABASE_URL`
- Убедитесь, что PostgreSQL сервис создан и запущен

### Ошибки при сборке
- Проверьте версию Python в `runtime.txt`
- Убедитесь, что все зависимости в `requirements.txt`

## 📞 Поддержка

При возникновении проблем:
1. Проверьте логи сборки и выполнения на Render
2. Убедитесь, что все переменные окружения заданы
3. Проверьте статус PostgreSQL сервиса

## 🎉 Готово!

Ваше чат-приложение готово к использованию! Пользователи могут:
- Регистрироваться и общаться в реальном времени
- Создавать группы и приватные чаты
- Ставить лайки и соревноваться в таблице лидеров
- Удалять свои сообщения и управлять группами

**URL вашего приложения:** `https://your-app-name.onrender.com`