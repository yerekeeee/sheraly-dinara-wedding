from django.db import models

class Guest(models.Model):
    ATTENDANCE_CHOICES = [
        ('ia', 'Иә, келемін'),
        ('joq', 'Жоқ, келе алмаймын'),
    ]

    name = models.CharField(max_length=200, verbose_name="Аты-жөні")
    spouse = models.CharField(max_length=200, blank=True, null=True, verbose_name="Жұбайыңыздың аты-жөні")
    attendance = models.CharField(max_length=10, choices=ATTENDANCE_CHOICES, verbose_name="Тойға келесіз бе?")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Тіркелген уақыты")

    def __str__(self):
        return f"{self.name} - {self.get_attendance_display()}"

    class Meta:
        verbose_name = "Қонақ"
        verbose_name_plural = "Қонақтар"