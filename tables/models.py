from django.db import models
from evenement.models import Evenement


class TableReception(models.Model):

    evenement = models.ForeignKey(
        Evenement,
        on_delete=models.CASCADE,
        related_name="tables"
    )

    nom = models.CharField(
        max_length=100,
        verbose_name="Nom de la table"
    )

    capacite = models.PositiveIntegerField(
        default=10,
        verbose_name="Capacité"
    )

    depassement_autorise = models.BooleanField(
        default=False,
        verbose_name="Dépassement autorisé"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description"
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"{self.nom} - {self.evenement.nom}"


    class Meta:
        verbose_name = "Table de réception"
        verbose_name_plural = "Tables de réception"
        ordering = ["nom"]