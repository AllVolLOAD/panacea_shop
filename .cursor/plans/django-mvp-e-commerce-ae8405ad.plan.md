<!-- ae8405ad-c21f-4f94-9251-ca6988ea345e 3dc70a76-3821-4fa6-bb11-c94083e1297e -->
# План реализации MVP интернет-магазина

## Архитектура проекта

**Стек:**

- Backend: Django + Django REST Framework (для будущего расширения)
- Frontend: Django templates + Tailwind CSS
- БД: SQLite (на старте)
- Уведомления: Email (SMTP) + Telegram Bot API
- Аналитика: Яндекс.Метрика
- Защита: Google reCAPTCHA v3

## Структура проекта

```
madmax/
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── nginx/
│   └── nginx.conf
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── products/
│   ├── models.py (Product, ProductVariant)
│   ├── admin.py
│   └── migrations/
├── orders/
│   ├── models.py (Order, OrderItem)
│   ├── admin.py
│   ├── views.py (cart, checkout, thank_you)
│   ├── forms.py (OrderForm)
│   ├── cart.py (логика корзины в сессии)
│   ├── notifications.py (email + telegram)
│   └── migrations/
├── landing/
│   ├── views.py (home)
│   └── templates/landing/
│       ├── base.html
│       ├── index.html
│       ├── cart.html (модалка корзины)
│       └── checkout.html
├── legal/
│   ├── views.py (privacy, terms)
│   └── templates/legal/
│       ├── privacy.html
│       └── terms.html
└── static/
    └── css/ (Tailwind через CDN или скомпилированный)
```

## Этапы реализации

### 1. Инициализация проекта

- Создать Django проект с правильной структурой
- Настроить settings.py (INSTALLED_APPS, MIDDLEWARE, база данных)
- Добавить requirements.txt с зависимостями
- Настроить статические файлы и медиа
- Создать базовый .env файл для конфигурации

### 2. Модели данных

**products/models.py:**

- `Product`: name, description, slug, is_active, created_at
- `ProductVariant`: product (FK), name, volume_ml, price, is_active

**orders/models.py:**

- `Order`: id (номер), created_at, customer_name, phone, contact_channel (choices: sms/whatsapp/telegram), comment, status (choices: new/in_progress/done/canceled), utm_source, utm_campaign
- `OrderItem`: order (FK), product_variant (FK), quantity, price_at_moment

### 3. Django Admin

- Настроить админку для Product и ProductVariant
- Настроить админку для Order с:
  - Список заказов с фильтрами по статусу
  - Поиск по телефону/имени
  - Поле "заметки менеджера" (notes)
  - Быстрое изменение статуса
- Настроить OrderItem как inline в Order

### 4. Лендинг страница

**landing/templates/landing/index.html:**

- Хедер с логотипом/названием
- Блок "проблема/решение"
- Блок "состав/безопасность" (INCI, противопоказания, срок годности)
- Блок "до/после" или отзывы (структура, контент можно добавить позже)
- **Блок продукта с выбором объёма** (ключевой блок)
  - Отображение двух вариантов (30 мл, 50 мл)
  - Кнопка "Купить" для выбранного варианта
- Блок FAQ
- Футер с юридическими ссылками
- Интеграция Яндекс.Метрики с событиями (view_product, select_variant, click_buy)

### 5. Чекаут форма

**orders/forms.py:**

- `OrderForm` с полями:
  - product_variant (скрытое, передаётся из лендинга)
  - customer_name
  - phone (с валидацией и маской)
  - contact_channel (radio: SMS/WhatsApp/Telegram)
  - comment (опционально)
  - agreement (чекбокс согласия)
  - reCAPTCHA token

**orders/views.py:**

- `checkout_view`: GET - отображает форму, POST - обрабатывает заказ
  - Валидация reCAPTCHA
  - Rate limiting (django-ratelimit)
  - Создание Order + OrderItem
  - Вызов notify_manager(order)
  - Редирект на thank_you
- `thank_you_view`: страница благодарности

### 6. Система уведомлений

**orders/notifications.py:**

- `notify_manager(order)`: отправляет email и Telegram сообщение менеджеру
  - Email: шаблон с деталями заказа
  - Telegram: сообщение через Bot API
- `notify_customer(order, template="created")`: заготовка для будущих уведомлений клиенту
- Настройки в settings.py: EMAIL_BACKEND, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

### 7. Юридические страницы

**legal/views.py:**

- `privacy_policy_view`: политика конфиденциальности
- `terms_of_service_view`: пользовательское соглашение/оферта

**legal/templates/legal/:**

- Простые текстовые страницы (контент можно заполнить позже)

### 8. Защита и валидация

- Google reCAPTCHA v3 в форме заказа
- Rate limiting на POST /checkout (django-ratelimit: 3 заказа с одного IP в минуту)
- Валидация телефона (маска + проверка формата)
- Honeypot поле (опционально, дополнительная защита)

### 9. Аналитика

- Интеграция Яндекс.Метрики в base.html
- События:
  - `view_product` - при загрузке страницы с товаром
  - `select_variant` - при выборе объёма
  - `click_buy` - при нажатии "Купить"
  - `submit_order` - при отправке формы (с данными: variant_id, price, utm_source)

### 5. Корзина (Cart)

**orders/cart.py:**

- Функции для работы с корзиной в сессии Django:
  - `get_cart(request)` - получить корзину из сессии
  - `add_to_cart(request, variant_id, quantity=1)` - добавить товар
  - `update_cart_item(request, variant_id, quantity)` - изменить количество
  - `remove_from_cart(request, variant_id)` - удалить товар
  - `clear_cart(request)` - очистить корзину
  - `get_cart_total(request)` - подсчитать итоговую сумму
- Структура в сессии: `cart = {variant_id: quantity, ...}`

**orders/views.py (дополнительно):**

- `add_to_cart_view(request, variant_id)` - AJAX endpoint для добавления
- `update_cart_view(request, variant_id, quantity)` - AJAX для обновления
- `remove_from_cart_view(request, variant_id)` - AJAX для удаления
- `cart_view(request)` - просмотр корзины (модалка или отдельная страница)

**UI корзины:**

- Иконка корзины в хедере с бейджем количества товаров
- Модалка корзины при клике (или отдельная страница)
- В корзине: список товаров, количество (с +/-), цена за единицу, итого
- Кнопка "Оформить заказ" → переход к чекауту
- Кнопка "В корзину" на лендинге вместо прямого "Купить"

**Интеграция с чекаутом:**

- При оформлении заказа данные берутся из корзины (сессии)
- После успешного создания заказа корзина очищается

### 6. Чекаут форма

**orders/forms.py:**

- `OrderForm` с полями:
  - customer_name
  - phone (с валидацией и маской)
  - contact_channel (radio: SMS/WhatsApp/Telegram)
  - comment (опционально)
  - agreement (чекбокс согласия)
  - reCAPTCHA token
- Данные о товарах берутся из корзины (сессии), не из формы

**orders/views.py:**

- `checkout_view`: GET - отображает форму, POST - обрабатывает заказ
  - Проверка что корзина не пустая
  - Валидация reCAPTCHA
  - Rate limiting (django-ratelimit)
  - Создание Order + OrderItem для каждого товара в корзине
  - Вызов notify_manager(order)
  - Очистка корзины
  - Редирект на thank_you
- `thank_you_view`: страница благодарности

## Файлы для создания/изменения

**Основные файлы:**

- `config/settings.py` - настройки Django
- `config/urls.py` - маршрутизация
- `products/models.py` - модели товаров
- `orders/models.py` - модели заказов
- `orders/views.py` - обработка чекаута
- `orders/forms.py` - форма заказа
- `orders/notifications.py` - уведомления
- `landing/views.py` - главная страница
- `landing/templates/landing/index.html` - лендинг
- `landing/templates/landing/checkout.html` - форма заказа
- `legal/views.py` - юридические страницы

**Зависимости:**

- django
- djangorestframework
- django-ratelimit
- requests (для Telegram API)
- python-decouple (для .env)
- google-recaptcha (django-recaptcha)

## Важные моменты

1. **Модели**: Сразу заложить правильную структуру для будущего расширения
2. **Уведомления**: Слой абстракции (notify_manager/notify_customer) для легкого добавления новых каналов
3. **Статусы заказов**: Минимальный набор (new, in_progress, done, canceled)
4. **Аналитика**: Структура событий готова, данные собираются с первого дня
5. **Защита**: reCAPTCHA + rate limiting на старте достаточно
6. **Юридическое**: Простые текстовые страницы, контент можно добавить позже