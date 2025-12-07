from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    """Inline для позиций заказа"""
    model = OrderItem
    extra = 0
    fields = ('product_variant', 'quantity', 'price_at_moment', 'subtotal_display')
    readonly_fields = ('subtotal_display',)
    
    def subtotal_display(self, obj):
        """Подсчитать сумму по позиции"""
        if obj.pk:
            return f"{obj.get_subtotal():.2f} ₽"
        return "-"
    subtotal_display.short_description = 'Сумма'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Админка для заказов"""
    list_display = ('id', 'customer_name', 'phone', 'get_contact_channels_display', 'status', 'created_at', 'get_total_display')
    list_filter = ('status', 'contact_channel', 'created_at')
    search_fields = ('customer_name', 'phone', 'id')
    list_editable = ('status',)
    readonly_fields = ('id', 'created_at', 'get_total_display')
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('id', 'created_at', 'status')
        }),
                ('Данные клиента', {
                    'fields': ('customer_name', 'phone', 'contact_channel'),
                    'description': 'Способы связи хранятся через запятую (sms,whatsapp,telegram)'
                }),
        ('Дополнительно', {
            'fields': ('comment', 'notes', 'utm_source', 'utm_campaign')
        }),
        ('Итого', {
            'fields': ('get_total_display',),
            'classes': ('wide',)
        }),
    )
    
    def get_total_display(self, obj):
        """Отобразить общую сумму заказа"""
        if obj.pk:
            return f"{obj.get_total():.2f} ₽"
        return "-"
    get_total_display.short_description = 'Сумма заказа'
    
    def get_contact_channels_display(self, obj):
        """Отобразить способы связи"""
        return obj.get_contact_channels_display()
    get_contact_channels_display.short_description = 'Способ связи'
    
    def get_readonly_fields(self, request, obj=None):
        """Сделать id и created_at readonly только при редактировании"""
        if obj:  # редактирование существующего объекта
            return self.readonly_fields
        return ('id',)  # при создании только id readonly (created_at будет auto_now_add)
    
    actions = ['mark_in_progress', 'mark_done', 'mark_canceled']
    
    def mark_in_progress(self, request, queryset):
        """Действие: перевести в работу"""
        queryset.update(status='in_progress')
        self.message_user(request, f"{queryset.count()} заказ(ов) переведено в работу.")
    mark_in_progress.short_description = "Перевести выбранные заказы в работу"
    
    def mark_done(self, request, queryset):
        """Действие: отметить как выполненные"""
        queryset.update(status='done')
        self.message_user(request, f"{queryset.count()} заказ(ов) отмечено как выполненные.")
    mark_done.short_description = "Отметить выбранные заказы как выполненные"
    
    def mark_canceled(self, request, queryset):
        """Действие: отменить"""
        queryset.update(status='canceled')
        self.message_user(request, f"{queryset.count()} заказ(ов) отменено.")
    mark_canceled.short_description = "Отменить выбранные заказы"
