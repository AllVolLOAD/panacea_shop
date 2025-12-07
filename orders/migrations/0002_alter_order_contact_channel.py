# Generated manually

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('orders', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='order',
            name='contact_channel',
            field=models.CharField(help_text='Способы связи через запятую (sms,whatsapp,telegram)', max_length=100, verbose_name='Способ связи'),
        ),
    ]

