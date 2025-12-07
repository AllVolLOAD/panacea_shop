from django import forms
from captcha.fields import ReCaptchaField
from captcha.widgets import ReCaptchaV3


class OrderForm(forms.Form):
    """Форма оформления заказа"""
    
    CONTACT_CHANNEL_CHOICES = [
        ('sms', 'SMS'),
        ('whatsapp', 'WhatsApp'),
        ('telegram', 'Telegram'),
    ]
    
    customer_name = forms.CharField(
        max_length=200,
        label='Ваше имя',
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent',
            'placeholder': 'Введите ваше имя'
        }),
        required=True
    )
    
    phone = forms.CharField(
        max_length=20,
        label='Телефон',
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent',
            'placeholder': '+7 (___) ___-__-__',
            'type': 'tel'
        }),
        required=True
    )
    
    contact_channel = forms.MultipleChoiceField(
        choices=CONTACT_CHANNEL_CHOICES,
        label='Способ связи (можно выбрать несколько)',
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'form-checkbox text-purple-600'
        }),
        required=True,
        help_text='Выберите один или несколько способов связи'
    )
    
    comment = forms.CharField(
        max_length=1000,
        label='Комментарий (необязательно)',
        widget=forms.Textarea(attrs={
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent',
            'rows': 4,
            'placeholder': 'Дополнительная информация к заказу'
        }),
        required=False
    )
    
    agreement = forms.BooleanField(
        label='Согласен на обработку персональных данных',
        widget=forms.CheckboxInput(attrs={
            'class': 'form-checkbox text-purple-600'
        }),
        required=True
    )
    
    # reCAPTCHA будет добавлена динамически в шаблоне, если настроена
    # captcha = ReCaptchaField(widget=ReCaptchaV3())

