from django.db import models


class Evenement(models.Model):
    """
    Représente un événement (mariage, conférence,
    anniversaire, gala, etc.).
    """

    STATUT_CHOICES = [
        ("PREPARATION", "En préparation"),
        ("OUVERT", "Ouvert"),
        ("TERMINE", "Terminé"),
        ("ANNULE", "Annulé"),
    ]

    nom = models.CharField(
        max_length=200,
        verbose_name="Nom de l'événement"
    )

    date = models.DateField(
        verbose_name="Date de l'événement"
    )

    heure = models.TimeField(
        verbose_name="Heure"
    )

    lieu = models.CharField(
        max_length=255,
        verbose_name="Lieu"
    )

    organisateur = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="Organisateur"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Description"
    )

    image = models.ImageField(
        upload_to="evenements/",
        blank=True,
        null=True,
        verbose_name="Image"
    )

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default="PREPARATION",
        verbose_name="Statut"
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )

    date_modification = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Événement"
        verbose_name_plural = "Événements"
        ordering = ["-date", "-heure"]