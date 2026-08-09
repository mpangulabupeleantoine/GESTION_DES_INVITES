from django import forms

from .models import TableReception


class TableReceptionForm(forms.ModelForm):

    class Meta:
        model = TableReception
        fields = [
            "evenement",
            "nom",
            "capacite",
            "depassement_autorise",
            "description",
        ]

        widgets = {
            "evenement": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
            "nom": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Nom de la table",
                }
            ),
            "capacite": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                }
            ),
            "depassement_autorise": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Description de la table",
                }
            ),
        }

        labels = {
            "evenement": "Événement",
            "nom": "Nom de la table",
            "capacite": "Capacité",
            "depassement_autorise": "Dépassement autorisé",
            "description": "Description",
        }