from django.db import models
from products.models import ProductVariant


class Order(models.Model):
    """Модель заказа"""
    
    CONTACT_CHANNEL_CHOICES = [
        ('sms', 'SMS'),
        ('whatsapp', 'WhatsApp'),
        ('telegram', 'Telegram'),
    ]
    
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('in_progress', 'В работе'),
        ('done', 'Выполнен'),
        ('canceled', 'Отменён'),
    ]
    
    id = models.AutoField(primary_key=True, verbose_name='Номер заказа')
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    customer_name = models.CharField(
        max_length=200,
        verbose_name='Имя клиента'
    )
    phone = models.CharField(
        max_length=20,
        verbose_name='Телефон'
    )
    contact_channel = models.CharField(
        max_length=100,
        verbose_name='Способ связи',
        help_text='Способы связи через запятую (sms,whatsapp,telegram)'
    )
    comment = models.TextField(
        blank=True,
        verbose_name='Комментарий',
        help_text='Комментарий от клиента'
    )
    notes = models.TextField(
        blank=True,
        verbose_name='Заметки менеджера',
        help_text='Внутренние заметки по заказу'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name='Статус'
    )
    utm_source = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='UTM Source',
        help_text='Источник трафика'
    )
    utm_campaign = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='UTM Campaign',
        help_text='Название кампании'
    )

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']

    def __str__(self):
        return f"Заказ №{self.id} от {self.customer_name}"

    def get_total(self):
        """Подсчитать общую сумму заказа"""
        return sum(item.get_subtotal() for item in self.items.all())
    
    get_total.short_description = 'Сумма заказа'
    
    def get_contact_channels_display(self):
        """Получить отформатированный список способов связи"""
        channels = self.contact_channel.split(',')
        channel_names = {
            'sms': 'SMS',
            'whatsapp': 'WhatsApp',
            'telegram': 'Telegram',
        }
        return ', '.join([channel_names.get(ch.strip(), ch.strip()) for ch in channels if ch.strip()])


class OrderItem(models.Model):
    """Модель позиции заказа"""
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='Заказ'
    )
    product_variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.PROTECT,
        verbose_name='Вариант товара'
    )
    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name='Количество'
    )
    price_at_moment = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена на момент заказа',
        help_text='Цена товара на момент оформления заказа'
    )

    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказа'
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.product_variant} x{self.quantity}"

    def get_subtotal(self):
        """Подсчитать сумму по позиции"""
        return self.price_at_moment * self.quantity
    
    get_subtotal.short_description = 'Сумма'
