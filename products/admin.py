from django.contrib import admin
from .models import Product, ProductVariant


class ProductVariantInline(admin.TabularInline):
    """Inline для вариантов товара"""
    model = ProductVariant
    extra = 1
    fields = ('name', 'volume_ml', 'price', 'is_active')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Админка для товаров"""
    list_display = ('name', 'slug', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductVariantInline]
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'slug', 'is_active')
        }),
        ('Медиа', {
            'fields': ('image', 'video'),
        }),
        ('Описание', {
            'fields': ('description',),
            'classes': ('wide',)
        }),
    )


@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    """Админка для вариантов товара (отдельно, если нужно)"""
    list_display = ('product', 'name', 'volume_ml', 'price', 'is_active')
    list_filter = ('is_active', 'product')
    search_fields = ('product__name', 'name')
    list_editable = ('price', 'is_active')
