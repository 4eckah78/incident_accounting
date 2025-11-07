from django.db import models

class Incident(models.Model):
    STATUS_CHOICES = [
        ('no_internet', 'Не в сети'),
        ('no_answer', 'Точка не отвечает'),
        ('report_error', 'Отчёт не выгрузился'),
    ]

    SOURCE_CHOICES = [
        ('operator', 'Оператор'),
        ('monitoring', 'Мониторинг'),
        ('partner', 'Партнёр'),
    ]

    id = models.AutoField(primary_key=True)
    description = models.TextField(verbose_name='Описание')
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        verbose_name='Статус'
    )
    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES,
        verbose_name='Источник'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Время создания'
    )
    def __str__(self):
        return f"Инцидент #{self.id} ({self.status})"

    class Meta:
        verbose_name = 'Инцидент'
        verbose_name_plural = 'Инциденты'
