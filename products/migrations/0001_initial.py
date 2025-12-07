# Generated manually

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Product',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(help_text='Название товара', max_length=200, verbose_name='Название')),
                ('description', models.TextField(blank=True, help_text='Подробное описание товара', verbose_name='Описание')),
                ('slug', models.SlugField(help_text='Уникальный идентификатор для URL', max_length=200, unique=True, verbose_name='URL-адрес')),
                ('is_active', models.BooleanField(default=True, help_text='Отображается ли товар на сайте', verbose_name='Активен')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')),
            ],
            options={
                'verbose_name': 'Товар',
                'verbose_name_plural': 'Товары',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='ProductVariant',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(help_text='Например: 30 мл, 50 мл', max_length=100, verbose_name='Название варианта')),
                ('volume_ml', models.PositiveIntegerField(help_text='Объём в миллилитрах', verbose_name='Объём (мл)')),
                ('price', models.DecimalField(decimal_places=2, help_text='Цена в рублях', max_digits=10, verbose_name='Цена')),
                ('is_active', models.BooleanField(default=True, help_text='Доступен ли этот вариант для заказа', verbose_name='Активен')),
                ('product', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='variants', to='products.product', verbose_name='Товар')),
            ],
            options={
                'verbose_name': 'Вариант товара',
                'verbose_name_plural': 'Варианты товаров',
                'ordering': ['product', 'volume_ml'],
            },
        ),
    ]

