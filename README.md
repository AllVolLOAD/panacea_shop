# MADMAX - Лендинг с формой заказа

MVP лендинга для продажи крема с возможностью оформления заказа.

## Технологии

- Django 5.0
- Django REST Framework
- Tailwind CSS
- SQLite (на старте) / PostgreSQL (для продакшена)
- Docker & Docker Compose

## Быстрый старт

### 1. Установка зависимостей

```bash
# Создать виртуальное окружение
python -m venv venv

# Активировать (Windows)
venv\Scripts\activate

# Активировать (Linux/Mac)
source venv/bin/activate

# Установить зависимости
pip install -r requirements.txt
```

Если pip упирается в 403/ProxyError (корпоративный прокси или VPN):

- Linux/Mac: `./scripts/clear_proxy_env.sh && pip install -r requirements.txt`
- Windows PowerShell: `./scripts/clear_proxy_env.ps1 ; pip install -r requirements.txt`

Скрипты просто убирают HTTP(S)_PROXY из текущей сессии, чтобы pip ходил напрямую к PyPI. Если прокси всё равно блокирует HTTPS-трафик, скачайте колёсико Pillow вручную (например, `Pillow‑10.4.0‑cp311‑cp311‑manylinux2014_x86_64.whl`) и установите: `pip install ./Pillow-10.4.0-cp311-cp311-manylinux2014_x86_64.whl`. После успешной установки Pillow и остальных зависимостей повторите проверку `python manage.py check`.

**Полностью офлайн (без PyPI)**

1. На машине с интернетом скачайте все зависимости в папку `wheels/`: `python -m pip download -r requirements.txt -d wheels`.
2. Скопируйте каталог `wheels/` в контейнер (например, через volume-монтаж `-v /path/to/wheels:/workspace/panacea_shop/wheels`).
3. В контейнере выполните `./scripts/install_from_wheels.sh ./wheels` — скрипт очистит proxy-переменные и установит зависимости флагами `--no-index --find-links`.
4. Запустите проверку `python manage.py check` или `python manage.py runserver --skip-checks`.
5. Если сервер поднять нельзя, но нужен HTML-превью лендинга, отрендерите статичный файл: `python manage.py render_preview --output dist/preview.html` и откройте полученный `dist/preview.html` в браузере.

### 2. Настройка окружения

Создайте файл `.env` на основе `.env.example`:

```bash
# Скопируйте пример
cp .env.example .env

# Отредактируйте .env и заполните необходимые значения
```

Минимальные настройки для разработки:
- `SECRET_KEY` - сгенерируйте новый ключ
- `DEBUG=True`
- Остальные настройки можно оставить по умолчанию

### 3. Применение миграций

```bash
python manage.py migrate
```

### 4. Создание суперпользователя

```bash
python manage.py createsuperuser
```

### 5. Запуск сервера разработки

```bash
python manage.py runserver
```

Если доступ в интернет ограничен и зависимости не ставятся, можно посмотреть статику лендинга без базы данных по адресу `/preview/`:

```bash
python manage.py runserver --skip-checks
# затем откройте http://127.0.0.1:8000/preview/
```

Сайт будет доступен по адресу: http://127.0.0.1:8000/

## Структура проекта

- `products/` - модели товаров (Product, ProductVariant)
- `orders/` - модели заказов, корзина, чекаут, уведомления
- `landing/` - главная страница лендинга
- `legal/` - юридические страницы (политика конфиденциальности, оферта)
- `config/` - настройки Django проекта

## Деплой

См. раздел "Docker и деплой" в плане проекта.

