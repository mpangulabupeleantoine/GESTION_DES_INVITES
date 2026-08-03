from django.db import models
from django.utils import timezone
from tables.models import TableReception
from django.core.exceptions import ValidationError


class Invitation(models.Model):

    TYPE_INVITATION = [
        ("SINGLE", "Singleton"),
        ("COUPLE", "Couple"),
        ("FAMILY", "Famille"),
        ("GROUP", "Groupe"),
    ]

    # Table de réception associée
    table = models.ForeignKey(
        TableReception,
        on_delete=models.CASCADE,
        related_name="invitations",
        verbose_name="Table de réception"
    )

    # Généré automatiquement
    numero_invitation = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        verbose_name="Numéro d'invitation"
    )

    # Nom de l'invité ou responsable du groupe
    nom_invite = models.CharField(
        max_length=200,
        verbose_name="Nom de l'invité"
    )

    # Facultatif
    telephone = models.CharField(
        max_length=30,
        blank=True,
        null=True,
        verbose_name="Téléphone"
    )

    # Type d'invitation
    type_invitation = models.CharField(
        max_length=20,
        choices=TYPE_INVITATION,
        default="SINGLE",
        verbose_name="Type d'invitation"
    )

    # Nombre de personnes représentées par cette invitation
    nombre_personnes = models.PositiveIntegerField(
        default=1,
        verbose_name="Nombre de personnes"
    )

    # Présence à l'événement
    present = models.BooleanField(
        default=False,
        verbose_name="Présent"
    )

    # Facultatif
    remarque = models.TextField(
        blank=True,
        null=True,
        verbose_name="Remarque"
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    def save(self, *args, **kwargs):

        if not self.numero_invitation:

            annee = timezone.now().year

            dernier_numero = Invitation.objects.count() + 1

            self.numero_invitation = (
                f"INV-{annee}-{dernier_numero:04d}"
            )

        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.numero_invitation} - {self.nom_invite}"


    class Meta:
        verbose_name = "Invitation"
        verbose_name_plural = "Invitations"
        ordering = ["numero_invitation"]