from django.db import models

from evenement.models import Evenement


class TableReception(models.Model):

    evenement = models.ForeignKey(
        Evenement,
        on_delete=models.CASCADE,
        related_name="tables",
        verbose_name="Événement"
    )

    nom = models.CharField(
        max_length=100,
        unique=True,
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
        null=True,
        verbose_name="Description"
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )

    def places_occupees(self):
        """
        Calcule le nombre total de personnes
        affectées à cette table.
        """

        return sum(
            invitation.nombre_personnes
            for invitation in self.invitations.all()
        )

    def places_restantes(self):
        """
        Calcule les places restantes.
        """

        reste = self.capacite - self.places_occupees()

        return max(reste, 0)

    def taux_occupation(self):
        """
        Calcule le pourcentage d'occupation de la table.
        """

        if self.capacite == 0:
            return 0

        return round(
            (self.places_occupees() / self.capacite) * 100,
            2
        )

    def est_complete(self):
        """
        Vérifie si la table est pleine.
        """

        return self.places_occupees() >= self.capacite

    def peut_accueillir(self, nombre_personnes):
        """
        Vérifie si la table peut accueillir
        un nombre donné de personnes.
        """

        nouvelle_total = (
            self.places_occupees()
            + nombre_personnes
        )

        if self.depassement_autorise:
            return True

        return nouvelle_total <= self.capacite

    def __str__(self):
        return f"{self.nom} - {self.evenement.nom}"

    class Meta:
        verbose_name = "Table de réception"
        verbose_name_plural = "Tables de réception"
        ordering = ["nom"]