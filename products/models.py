from django.db import models
from django.utils.text import slugify


class Product(models.Model):
    """Модель товара (крем)"""
    name = models.CharField(
        max_length=200,
        verbose_name='Название',
        help_text='Название товара'
    )
    description = models.TextField(
        verbose_name='Описание',
        help_text='Подробное описание товара',
        blank=True
    )
    slug = models.SlugField(
        max_length=200,
        unique=True,
        verbose_name='URL-адрес',
        help_text='Уникальный идентификатор для URL'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активен',
        help_text='Отображается ли товар на сайте'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name='Изображение товара',
        help_text='Основное изображение товара'
    )
    video = models.FileField(
        upload_to='products/videos/',
        blank=True,
        null=True,
        verbose_name='Видео',
        help_text='Видео о товаре (MP4, WebM и т.д.)'
    )

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class ProductVariant(models.Model):
    """Модель варианта товара (объём)"""
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='variants',
        verbose_name='Товар'
    )
    name = models.CharField(
        max_length=100,
        verbose_name='Название варианта',
        help_text='Например: 30 мл, 50 мл'
    )
    volume_ml = models.PositiveIntegerField(
        verbose_name='Объём (мл)',
        help_text='Объём в миллилитрах'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Цена',
        help_text='Цена в рублях'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Активен',
        help_text='Доступен ли этот вариант для заказа'
    )

    class Meta:
        verbose_name = 'Вариант товара'
        verbose_name_plural = 'Варианты товаров'
        ordering = ['product', 'volume_ml']

    def __str__(self):
        return f"{self.product.name} - {self.name}"
