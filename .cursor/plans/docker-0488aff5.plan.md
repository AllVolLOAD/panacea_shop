<!-- 0488aff5-ab41-4c1f-9ed9-8e8db5fdac2c 8f6ece9d-1073-464b-9ca3-428773c3a317 -->
# План: Корзина, Docker и верстка с параллаксом

## 1. Отображение общей стоимости в корзине

**Файлы для изменения:**

- `landing/templates/landing/index.html` - добавить элемент для отображения стоимости
- `landing/views.py` - передать `cart_total` в контекст (опционально, можно получать через AJAX)

**Изменения:**

- В хедере (строки 11-16) добавить элемент `<span id="cart-total">` рядом с иконкой корзины
- Обновить JavaScript функцию `updateCartCount()` → `updateCartInfo()` для обновления и количества, и стоимости
- Использовать `cart_total` из JSON ответов API (уже есть в `orders/views.py`)

## 2. Docker конфигурация

**Создать файлы:**

- `Dockerfile` - образ для Django приложения
- `docker-compose.yml` - оркестрация (Django + PostgreSQL + Nginx опционально)
- `.dockerignore` - исключения для Docker build
- `docker-compose.prod.yml` - продакшен конфигурация (опционально)

**Структура:**

- Multi-stage build для оптимизации
- PostgreSQL вместо SQLite
- Gunicorn как WSGI сервер
- Статические файлы через collectstatic
- Переменные окружения через .env

## 3. План верстки с параллаксом пчел

**Рекомендации по структуре:**

### Где верстать:

- **Основной файл**: `landing/templates/landing/index.html` - главная страница
- **CSS**: Добавить в `static/css/parallax.css` или inline в `<style>` блоке в `base.html`
- **JavaScript**: Добавить в `static/js/parallax-bees.js` или в блок `{% block extra_js %}`

### Технологии:

- **CSS**: Tailwind CSS (уже используется) + кастомные стили для анимации
- **JavaScript**: Vanilla JS для параллакса (requestAnimationFrame)
- **Изображения пчел**: SVG или PNG спрайты в `static/images/bees/`

### Реализация параллакса:

1. Создать контейнер с `position: fixed` для пчел (не мешает скроллу)
2. Использовать `transform: translateY()` на основе `window.scrollY`
3. Разные скорости для разных слоев (ближние быстрее, дальние медленнее)
4. Анимация через CSS `@keyframes` для движения пчел
5. Оптимизация: использовать `will-change` и `transform` вместо `top/left`

### Структура файлов:

```
static/
  css/
    parallax.css
  js/
    parallax-bees.js
  images/
    bees/
      bee-1.svg
      bee-2.svg
      bee-3.svg
```

### Интеграция:

- Добавить блок пчел после хедера или в начале body
- Использовать z-index для правильного наложения
- Адаптивность: скрывать на мобильных или упрощать анимацию

### To-dos

- [ ] Добавить отображение общей стоимости корзины в хедере рядом с иконкой
- [ ] Обновить JavaScript для синхронизации стоимости корзины через AJAX
- [ ] Создать Dockerfile для Django приложения с multi-stage build
- [ ] Создать docker-compose.yml с Django и PostgreSQL
- [ ] Создать .dockerignore для оптимизации сборки
- [ ] Создать структуру файлов для параллакса (CSS, JS, изображения пчел)
- [ ] Реализовать параллакс эффект с пролетающими пчелами