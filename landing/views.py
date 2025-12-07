from django.shortcuts import render
from django.conf import settings
from products.models import Product, ProductVariant


def home(request):
    """Главная страница лендинга"""
    # Получаем активный товар (первый активный)
    product = Product.objects.filter(is_active=True).first()
    
    # Получаем активные варианты товара
    variants = ProductVariant.objects.filter(
        product=product,
        is_active=True
    ).order_by('volume_ml') if product else []
    
    # Получаем Яндекс.Метрику, но проверяем что это не placeholder
    yandex_metrica_id = getattr(settings, 'YANDEX_METRICA_ID', '')
    if yandex_metrica_id == 'your-yandex-metrika-id' or not yandex_metrica_id:
        yandex_metrica_id = ''
    
    context = {
        'product': product,
        'variants': variants,
        'YANDEX_METRICA_ID': yandex_metrica_id,
    }
    
    return render(request, 'landing/index.html', context)
