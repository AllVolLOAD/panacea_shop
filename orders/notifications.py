"""
Система уведомлений для заказов
"""
import requests
from django.conf import settings
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags


def notify_manager(order):
    """
    Отправить уведомление менеджеру о новом заказе
    
    Отправляет:
    - Email (если настроен)
    - Telegram сообщение (если настроен бот)
    """
    # Отправляем email
    try:
        send_order_email(order)
    except Exception as e:
        print(f"Ошибка отправки email: {e}")
    
    # Отправляем Telegram
    try:
        send_telegram_notification(order)
    except Exception as e:
        print(f"Ошибка отправки Telegram: {e}")


def send_order_email(order):
    """Отправить email менеджеру о новом заказе"""
    # Получаем список получателей
    recipients = getattr(settings, 'ORDER_NOTIFICATION_EMAILS', [])
    if not recipients:
        # Если не указаны получатели, используем EMAIL_HOST_USER
        if not settings.EMAIL_HOST_USER:
            return  # Email не настроен
        recipients = [settings.EMAIL_HOST_USER]
    
    subject = f'🛒 Новый заказ №{order.id} - MADMAX'
    
    # Формируем список товаров
    items = order.items.all()
    items_text = '\n'.join([
        f"- {item.product_variant.product.name} ({item.product_variant.name}) × {item.quantity} = {item.price_at_moment * item.quantity} ₽"
        for item in items
    ])
    
    # Текстовое сообщение
    message = f"""Новый заказ на сайте MADMAX

Номер заказа: {order.id}
Дата: {order.created_at.strftime('%d.%m.%Y %H:%M')}

Данные клиента:
Имя: {order.customer_name}
Телефон: {order.phone}
Способ связи: {order.get_contact_channels_display()}

Товары:
{items_text}

Итого: {order.get_total()} ₽"""
    
    if order.comment:
        message += f"\n\nКомментарий клиента:\n{order.comment}"
    
    # Получаем домен для ссылки (можно настроить в settings)
    domain = getattr(settings, 'SITE_DOMAIN', '127.0.0.1:8000')
    admin_url = f"http://{domain}/admin/orders/order/{order.id}/"
    message += f"\n\nСсылка на заказ в админке:\n{admin_url}"
    
    # HTML версия письма
    html_message = f"""
    <html>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h2 style="color: #7c3aed;">🛒 Новый заказ №{order.id}</h2>
            
            <div style="background: #f3f4f6; padding: 15px; border-radius: 8px; margin: 20px 0;">
                <p><strong>Номер заказа:</strong> {order.id}</p>
                <p><strong>Дата:</strong> {order.created_at.strftime('%d.%m.%Y %H:%M')}</p>
            </div>
            
            <h3 style="color: #7c3aed; border-bottom: 2px solid #7c3aed; padding-bottom: 5px;">Данные клиента</h3>
            <p><strong>Имя:</strong> {order.customer_name}</p>
            <p><strong>Телефон:</strong> <a href="tel:{order.phone}">{order.phone}</a></p>
            <p><strong>Способ связи:</strong> {order.get_contact_channels_display()}</p>
            
            <h3 style="color: #7c3aed; border-bottom: 2px solid #7c3aed; padding-bottom: 5px; margin-top: 30px;">Товары</h3>
            <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
                <thead>
                    <tr style="background: #f3f4f6;">
                        <th style="padding: 10px; text-align: left; border-bottom: 2px solid #ddd;">Товар</th>
                        <th style="padding: 10px; text-align: center; border-bottom: 2px solid #ddd;">Кол-во</th>
                        <th style="padding: 10px; text-align: right; border-bottom: 2px solid #ddd;">Сумма</th>
                    </tr>
                </thead>
                <tbody>
"""
    
    for item in items:
        html_message += f"""
                    <tr>
                        <td style="padding: 10px; border-bottom: 1px solid #eee;">
                            {item.product_variant.product.name}<br>
                            <small style="color: #666;">{item.product_variant.name}</small>
                        </td>
                        <td style="padding: 10px; text-align: center; border-bottom: 1px solid #eee;">{item.quantity}</td>
                        <td style="padding: 10px; text-align: right; border-bottom: 1px solid #eee;">{item.price_at_moment * item.quantity} ₽</td>
                    </tr>
"""
    
    html_message += f"""
                </tbody>
                <tfoot>
                    <tr>
                        <td colspan="2" style="padding: 10px; text-align: right; font-weight: bold; border-top: 2px solid #7c3aed;">Итого:</td>
                        <td style="padding: 10px; text-align: right; font-weight: bold; font-size: 1.2em; color: #7c3aed; border-top: 2px solid #7c3aed;">{order.get_total()} ₽</td>
                    </tr>
                </tfoot>
            </table>
"""
    
    if order.comment:
        html_message += f"""
            <div style="background: #fef3c7; padding: 15px; border-radius: 8px; margin: 20px 0; border-left: 4px solid #f59e0b;">
                <strong>Комментарий клиента:</strong><br>
                {order.comment}
            </div>
"""
    
    html_message += f"""
            <div style="margin-top: 30px; padding: 15px; background: #e0e7ff; border-radius: 8px; text-align: center;">
                <a href="{admin_url}" style="display: inline-block; padding: 12px 24px; background: #7c3aed; color: white; text-decoration: none; border-radius: 6px; font-weight: bold;">
                    Открыть заказ в админке
                </a>
            </div>
        </div>
    </body>
    </html>
    """
    
    # Отправляем письмо с HTML версией
    email = EmailMultiAlternatives(
        subject=subject,
        body=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=recipients,
    )
    email.attach_alternative(html_message, "text/html")
    email.send(fail_silently=False)


def send_telegram_notification(order):
    """Отправить уведомление в Telegram"""
    bot_token = getattr(settings, 'TELEGRAM_BOT_TOKEN', '')
    chat_id = getattr(settings, 'TELEGRAM_CHAT_ID', '')
    
    if not bot_token or not chat_id:
        return  # Telegram не настроен
    
    # Формируем сообщение
    items_text = '\n'.join([
        f"• {item.product_variant.product.name} ({item.product_variant.name}) × {item.quantity} = {item.price_at_moment * item.quantity} ₽"
        for item in order.items.all()
    ])
    
    message = f"""🛒 *Новый заказ №{order.id}*

👤 *Клиент:* {order.customer_name}
📞 *Телефон:* {order.phone}
💬 *Способ связи:* {order.get_contact_channels_display()}

🛍️ *Товары:*
{items_text}

💰 *Итого:* {order.get_total()} ₽
"""
    
    if order.comment:
        message += f"\n💭 *Комментарий:* {order.comment}"
    
    message += f"\n\n📅 {order.created_at.strftime('%d.%m.%Y %H:%M')}"
    
    # Отправляем через Telegram Bot API
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    data = {
        'chat_id': chat_id,
        'text': message,
        'parse_mode': 'Markdown',
    }
    
    response = requests.post(url, data=data, timeout=10)
    response.raise_for_status()


def notify_customer(order, template="created"):
    """
    Отправить уведомление клиенту (заготовка для будущего)
    
    Args:
        order: Объект заказа
        template: Тип уведомления (created, confirmed, shipped, etc.)
    """
    # TODO: Реализовать отправку SMS/WhatsApp/Telegram клиенту
    # Пока оставляем заготовку
    pass

