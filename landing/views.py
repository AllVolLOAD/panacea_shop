from dataclasses import dataclass
from types import SimpleNamespace

from django.conf import settings
from django.shortcuts import render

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


@dataclass
class PreviewVariant:
    id: int
    name: str
    price: int
    volume_ml: int


def build_preview_context():
    """Генерирует контекст предпросмотра без подключения к БД."""
    hero_image = "https://images.unsplash.com/photo-1506617420156-8e4536971650?auto=format&fit=crop&w=900&q=80"
    product = SimpleNamespace(
        id=0,
        name="Крем с прополисом",
        description="Успокаивает воспаления и поддерживает барьер кожи без липкости",
        image=SimpleNamespace(url=hero_image),
        video=None,
    )

    variants = [
        PreviewVariant(id=1, name="Точечный 10 мл", price=990, volume_ml=10),
        PreviewVariant(id=2, name="Базовый 30 мл", price=1890, volume_ml=30),
        PreviewVariant(id=3, name="Семейный 50 мл", price=2590, volume_ml=50),
    ]

    return {
        'product': product,
        'variants': variants,
        'YANDEX_METRICA_ID': '',
    }


def preview(request):
    """Показ дизайна без необходимости в БД."""
    return render(request, 'landing/index.html', build_preview_context())
