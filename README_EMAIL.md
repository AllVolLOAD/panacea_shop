# Настройка Email уведомлений

## Быстрая настройка

### 1. Gmail

1. Включите двухфакторную аутентификацию в Google аккаунте
2. Создайте пароль приложения:
   - Перейдите: https://myaccount.google.com/apppasswords
   - Выберите "Почта" и "Другое устройство"
   - Скопируйте сгенерированный пароль (16 символов)

3. В файле `.env` укажите:
```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=ваш-email@gmail.com
EMAIL_HOST_PASSWORD=ваш-пароль-приложения
DEFAULT_FROM_EMAIL=ваш-email@gmail.com
ORDER_NOTIFICATION_EMAILS=менеджер@example.com
```

### 2. Яндекс.Почта

1. Включите пароли приложений:
   - Перейдите: https://id.yandex.ru/security
   - Создайте пароль для почты

2. В файле `.env` укажите:
```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.yandex.ru
EMAIL_PORT=465
EMAIL_USE_SSL=True
EMAIL_HOST_USER=ваш-email@yandex.ru
EMAIL_HOST_PASSWORD=ваш-пароль-приложения
DEFAULT_FROM_EMAIL=ваш-email@yandex.ru
ORDER_NOTIFICATION_EMAILS=менеджер@example.com
```

### 3. Mail.ru

1. Включите пароли приложений в настройках почты

2. В файле `.env` укажите:
```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.mail.ru
EMAIL_PORT=465
EMAIL_USE_SSL=True
EMAIL_HOST_USER=ваш-email@mail.ru
EMAIL_HOST_PASSWORD=ваш-пароль-приложения
DEFAULT_FROM_EMAIL=ваш-email@mail.ru
ORDER_NOTIFICATION_EMAILS=менеджер@example.com
```

## Тестирование

Для тестирования без реальной отправки используйте:
```env
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

Письма будут выводиться в консоль сервера Django.

## Несколько получателей

Укажите несколько email через запятую:
```env
ORDER_NOTIFICATION_EMAILS=manager1@example.com,manager2@example.com,admin@example.com
```

## Проверка работы

После настройки создайте тестовый заказ на сайте. Письмо должно прийти на указанные адреса.

