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
        verbose_name="Table de réception",
    )

    numero_invitation = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        verbose_name="Numéro d'invitation",
    )

    nom_invite = models.CharField(
        max_length=200,
        verbose_name="Nom de l'invité",
    )

    telephone = models.CharField(
        max_length=30,
        blank=True,
        null=True,
        verbose_name="Téléphone",
    )

    type_invitation = models.CharField(
        max_length=20,
        choices=TYPE_INVITATION,
        default="SINGLE",
        verbose_name="Type d'invitation",
    )

    nombre_personnes = models.PositiveIntegerField(
        default=1,
        verbose_name="Nombre de personnes",
    )

    present = models.BooleanField(
        default=False,
        verbose_name="Présent",
    )

    remarque = models.TextField(
        blank=True,
        null=True,
        verbose_name="Remarque",
    )

    date_creation = models.DateTimeField(
        auto_now_add=True,
    )

    def clean(self):
        """
        Vérifie si la table possède encore
        suffisamment de places.
        """

        if not self.table:
            return

        places_actuelles = self.table.places_occupees()

        # Lors d'une modification, on retire
        # les personnes de cette invitation.
        if self.pk:
            ancienne_invitation = (
                Invitation.objects
                .filter(pk=self.pk)
                .first()
            )

            if ancienne_invitation:
                places_actuelles -= (
                    ancienne_invitation.nombre_personnes
                )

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

    def generer_numero_invitation(self):
        """
        Génère automatiquement un numéro unique.

        Exemple :
        INV-2026-0016
        INV-2026-0017
        INV-2026-0018
        """

        annee = timezone.now().year
        prefixe = f"INV-{annee}-"

        numeros_existants = (
            Invitation.objects
            .filter(numero_invitation__startswith=prefixe)
            .values_list("numero_invitation", flat=True)
        )

        plus_grand_numero = 0

        for numero in numeros_existants:

            try:
                partie = numero.split("-")[-1]
                valeur = int(partie)

                if valeur > plus_grand_numero:
                    plus_grand_numero = valeur

            except (ValueError, IndexError):
                continue

        prochain_numero = plus_grand_numero + 1

        numero = (
            f"{prefixe}{prochain_numero:04d}"
        )

        # Sécurité supplémentaire contre les doublons.
        while Invitation.objects.filter(
            numero_invitation=numero
        ).exists():

            prochain_numero += 1

            numero = (
                f"{prefixe}{prochain_numero:04d}"
            )

        return numero

    def save(self, *args, **kwargs):

        if not self.numero_invitation:
            self.numero_invitation = (
                self.generer_numero_invitation()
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
            "numero_invitation",
        ]
