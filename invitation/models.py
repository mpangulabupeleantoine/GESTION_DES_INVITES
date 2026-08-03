from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError

from tables.models import TableReception


class Invitation(models.Model):

    TYPE_INVITATION = [
        ("SINGLE", "Singleton"),
        ("COUPLE", "Couple"),
        ("FAMILY", "Famille"),
        ("GROUP", "Groupe"),
    ]


    table = models.ForeignKey(
        TableReception,
        on_delete=models.CASCADE,
        related_name="invitations",
        verbose_name="Table de réception"
    )


    numero_invitation = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        verbose_name="Numéro d'invitation"
    )


    nom_invite = models.CharField(
        max_length=200,
        verbose_name="Nom de l'invité"
    )


    telephone = models.CharField(
        max_length=30,
        blank=True,
        null=True,
        verbose_name="Téléphone"
    )


    type_invitation = models.CharField(
        max_length=20,
        choices=TYPE_INVITATION,
        default="SINGLE",
        verbose_name="Type d'invitation"
    )


    nombre_personnes = models.PositiveIntegerField(
        default=1,
        verbose_name="Nombre de personnes"
    )


    present = models.BooleanField(
        default=False,
        verbose_name="Présent"
    )


    remarque = models.TextField(
        blank=True,
        null=True,
        verbose_name="Remarque"
    )


    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    def clean(self):
        """
        Vérifie si la table possède encore
        suffisamment de places.
        """

        if not self.table:
            return


        places_actuelles = self.table.places_occupees()


        # Lors d'une modification,
        # on retire l'ancien nombre de personnes
        if self.pk:
            places_actuelles -= self.nombre_personnes


        nouveau_total = (
            places_actuelles
            + self.nombre_personnes
        )


        if (
            nouveau_total > self.table.capacite
            and not self.table.depassement_autorise
        ):
            raise ValidationError(
                f"La table {self.table.nom} "
                f"ne possède plus assez de places."
            )



    def save(self, *args, **kwargs):

        if not self.numero_invitation:

            annee = timezone.now().year

            dernier_numero = (
                Invitation.objects.count() + 1
            )

            self.numero_invitation = (
                f"INV-{annee}-{dernier_numero:04d}"
            )


        self.full_clean()

        super().save(*args, **kwargs)



    @property
    def statut_presence(self):
        """
        Retourne le texte de présence.
        """

        if self.present:
            return "Présent"

        return "Absent"



    def __str__(self):
        return (
            f"{self.numero_invitation} - "
            f"{self.nom_invite}"
        )



    class Meta:
        verbose_name = "Invitation"
        verbose_name_plural = "Invitations"
        ordering = [
            "numero_invitation"
        ]