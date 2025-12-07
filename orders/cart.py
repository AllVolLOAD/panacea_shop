"""
Логика работы с корзиной в сессии Django
"""
from decimal import Decimal
from products.models import ProductVariant


CART_SESSION_KEY = 'cart'


def get_cart(request):
    """
    Получить корзину из сессии
    
    Возвращает словарь: {variant_id: quantity, ...}
    """
    cart = request.session.get(CART_SESSION_KEY, {})
    # Преобразуем ключи в int (сессия хранит строки)
    return {int(k): int(v) for k, v in cart.items()}


def add_to_cart(request, variant_id, quantity=1):
    """
    Добавить товар в корзину
    
    Args:
        request: HTTP request
        variant_id: ID варианта товара
        quantity: Количество (по умолчанию 1)
    
    Returns:
        dict: Обновлённая корзина
    """
    cart = get_cart(request)
    
    # Проверяем, что вариант существует и активен
    try:
        variant = ProductVariant.objects.get(id=variant_id, is_active=True)
    except ProductVariant.DoesNotExist:
        return cart
    
    # Добавляем или обновляем количество
    if variant_id in cart:
        cart[variant_id] += quantity
    else:
        cart[variant_id] = quantity
    
    # Сохраняем в сессию
    request.session[CART_SESSION_KEY] = cart
    request.session.modified = True
    
    return cart


def update_cart_item(request, variant_id, quantity):
    """
    Изменить количество товара в корзине
    
    Args:
        request: HTTP request
        variant_id: ID варианта товара
        quantity: Новое количество
    
    Returns:
        dict: Обновлённая корзина
    """
    cart = get_cart(request)
    
    if quantity <= 0:
        # Если количество <= 0, удаляем из корзины
        return remove_from_cart(request, variant_id)
    
    if variant_id in cart:
        cart[variant_id] = quantity
        request.session[CART_SESSION_KEY] = cart
        request.session.modified = True
    
    return cart


def remove_from_cart(request, variant_id):
    """
    Удалить товар из корзины
    
    Args:
        request: HTTP request
        variant_id: ID варианта товара
    
    Returns:
        dict: Обновлённая корзина
    """
    cart = get_cart(request)
    
    if variant_id in cart:
        del cart[variant_id]
        request.session[CART_SESSION_KEY] = cart
        request.session.modified = True
    
    return cart


def clear_cart(request):
    """Очистить корзину"""
    if CART_SESSION_KEY in request.session:
        del request.session[CART_SESSION_KEY]
        request.session.modified = True


def get_cart_items(request):
    """
    Получить товары корзины с деталями
    
    Returns:
        list: Список словарей с информацией о товарах
    """
    cart = get_cart(request)
    items = []
    
    for variant_id, quantity in cart.items():
        try:
            variant = ProductVariant.objects.select_related('product').get(
                id=variant_id,
                is_active=True
            )
            items.append({
                'variant': variant,
                'quantity': quantity,
                'subtotal': variant.price * quantity,
            })
        except ProductVariant.DoesNotExist:
            # Если вариант больше не существует, пропускаем
            continue
    
    return items


def get_cart_total(request):
    """
    Подсчитать общую сумму корзины
    
    Returns:
        Decimal: Общая сумма
    """
    items = get_cart_items(request)
    return sum(item['subtotal'] for item in items)


def get_cart_count(request):
    """
    Получить общее количество товаров в корзине
    
    Returns:
        int: Общее количество
    """
    cart = get_cart(request)
    return sum(cart.values())

