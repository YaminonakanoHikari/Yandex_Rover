from django.db import models

class Rover(models.Model):
    # имя ровера (Бублик, Яша, Ян)
    name = models.CharField(max_length=100)

    # модель ровера (типа XR-12)
    model = models.CharField(max_length=100, blank=True)

    # дата создания записи
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

