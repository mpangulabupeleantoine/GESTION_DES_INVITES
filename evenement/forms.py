from django import forms
from .models import Evenement


class EvenementForm(forms.ModelForm):

    class Meta:
        model = Evenement

        fields = [
            "nom",
            "date",
            "heure",
            "lieu",
            "organisateur",
            "description",
            "image",
            "statut",
        ]

        widgets = {

            "nom": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Nom de l'événement"
                }
            ),

            "date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "heure": forms.TimeInput(
                attrs={
                    "class": "form-control",
                    "type": "time"
                }
            ),

            "lieu": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Lieu de l'événement"
                }
            ),

            "organisateur": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Nom de l'organisateur"
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Description de l'événement"
                }
            ),

            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control"
                }
            ),

            "statut": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),
        }