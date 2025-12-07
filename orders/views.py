from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.conf import settings
from .cart import (
    get_cart, add_to_cart, update_cart_item, remove_from_cart,
    clear_cart, get_cart_items, get_cart_total, get_cart_count
)
from .forms import OrderForm
from .models import Order, OrderItem
from .notifications import notify_manager


@require_http_methods(["POST"])
def add_to_cart_view(request):
    """AJAX endpoint для добавления товара в корзину"""
    try:
        variant_id = request.POST.get('variant_id')
        quantity = request.POST.get('quantity', 1)
        
        if not variant_id:
            return JsonResponse({'success': False, 'error': 'variant_id is required'}, status=400)
        
        variant_id = int(variant_id)
        quantity = int(quantity)
        
        cart = add_to_cart(request, variant_id, quantity)
        
        return JsonResponse({
            'success': True,
            'cart_count': get_cart_count(request),
            'cart_total': float(get_cart_total(request)),
        })
    except (ValueError, TypeError) as e:
        return JsonResponse({'success': False, 'error': f'Invalid data: {str(e)}'}, status=400)
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


@require_http_methods(["POST"])
def update_cart_view(request):
    """AJAX endpoint для обновления количества товара"""
    try:
        variant_id = int(request.POST.get('variant_id'))
        quantity = int(request.POST.get('quantity', 1))
        
        cart = update_cart_item(request, variant_id, quantity)
        
        return JsonResponse({
            'success': True,
            'cart_count': get_cart_count(request),
            'cart_total': float(get_cart_total(request)),
        })
    except (ValueError, TypeError):
        return JsonResponse({'success': False, 'error': 'Invalid data'}, status=400)


@require_http_methods(["POST"])
def remove_from_cart_view(request):
    """AJAX endpoint для удаления товара из корзины"""
    try:
        variant_id = int(request.POST.get('variant_id'))
        
        cart = remove_from_cart(request, variant_id)
        
        return JsonResponse({
            'success': True,
            'cart_count': get_cart_count(request),
            'cart_total': float(get_cart_total(request)),
        })
    except (ValueError, TypeError):
        return JsonResponse({'success': False, 'error': 'Invalid data'}, status=400)


def cart_view(request):
    """Просмотр корзины (для модалки или отдельной страницы)"""
    # Если это AJAX запрос, возвращаем JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        items = get_cart_items(request)
        total = get_cart_total(request)
        return JsonResponse({
            'success': True,
            'cart_count': get_cart_count(request),
            'cart_total': float(total),
            'items': [
                {
                    'variant_id': item['variant'].id,
                    'variant_name': item['variant'].name,
                    'product_name': item['variant'].product.name,
                    'quantity': item['quantity'],
                    'price': float(item['variant'].price),
                    'subtotal': float(item['subtotal']),
                }
                for item in items
            ]
        })
    
    # Обычный запрос - возвращаем HTML
    items = get_cart_items(request)
    total = get_cart_total(request)
    
    context = {
        'cart_items': items,
        'cart_total': total,
        'cart_count': get_cart_count(request),
    }
    
    return render(request, 'landing/cart.html', context)


def checkout_view(request):
    """Страница оформления заказа"""
    # Проверяем, что корзина не пустая
    cart_count = get_cart_count(request)
    if cart_count == 0:
        return redirect('landing:home')
    
    if request.method == 'POST':
        form = OrderForm(request.POST)
        
        if form.is_valid():
            # Создаём заказ
            # Преобразуем список способов связи в строку через запятую
            contact_channels = ','.join(form.cleaned_data['contact_channel'])
            
            order = Order.objects.create(
                customer_name=form.cleaned_data['customer_name'],
                phone=form.cleaned_data['phone'],
                contact_channel=contact_channels,
                comment=form.cleaned_data.get('comment', ''),
                utm_source=request.GET.get('utm_source', ''),
                utm_campaign=request.GET.get('utm_campaign', ''),
            )
            
            # Создаём позиции заказа из корзины
            cart_items = get_cart_items(request)
            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product_variant=item['variant'],
                    quantity=item['quantity'],
                    price_at_moment=item['variant'].price,
                )
            
            # Отправляем уведомление менеджеру
            try:
                notify_manager(order)
            except Exception as e:
                # Логируем ошибку, но не прерываем процесс
                print(f"Ошибка отправки уведомления: {e}")
            
            # Очищаем корзину
            clear_cart(request)
            
            # Редирект на страницу благодарности
            return redirect('orders:thank_you', order_id=order.id)
    else:
        form = OrderForm()
    
    cart_items = get_cart_items(request)
    cart_total = get_cart_total(request)
    
    # Проверяем, что reCAPTCHA настроена (не placeholder)
    recaptcha_key = getattr(settings, 'RECAPTCHA_PUBLIC_KEY', '')
    if recaptcha_key == 'your-recaptcha-public-key' or not recaptcha_key:
        recaptcha_key = ''
    
    context = {
        'form': form,
        'cart_items': cart_items,
        'cart_total': cart_total,
        'RECAPTCHA_PUBLIC_KEY': recaptcha_key,
    }
    
    return render(request, 'landing/checkout.html', context)


def thank_you_view(request, order_id):
    """Страница благодарности после оформления заказа"""
    try:
        order = Order.objects.get(id=order_id)
    except Order.DoesNotExist:
        return redirect('landing:home')
    
    context = {
        'order': order,
    }
    
    return render(request, 'landing/thank_you.html', context)

