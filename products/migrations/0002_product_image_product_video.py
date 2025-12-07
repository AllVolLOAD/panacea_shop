# Generated manually

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='product',
            name='image',
            field=models.ImageField(blank=True, help_text='Основное изображение товара', null=True, upload_to='products/', verbose_name='Изображение товара'),
        ),
        migrations.AddField(
            model_name='product',
            name='video',
            field=models.FileField(blank=True, help_text='Видео о товаре (MP4, WebM и т.д.)', null=True, upload_to='products/videos/', verbose_name='Видео'),
        ),
    ]

