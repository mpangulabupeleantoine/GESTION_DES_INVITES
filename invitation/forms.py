from django import forms

from .models import Invitation


class InvitationForm(forms.ModelForm):

    class Meta:

        model = Invitation

        fields = [
            "table",
            "nom_invite",
            "telephone",
            "type_invitation",
            "nombre_personnes",
            "present",
            "remarque",
        ]

        widgets = {

            "table": forms.Select(
                attrs={
                    "class": "form-select recherche-table",
                    "data-placeholder": "Rechercher une table...",
                }
            ),

            "nom_invite": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Nom complet de l'invité",
                }
            ),

            "telephone": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Numéro de téléphone",
                }
            ),

            "type_invitation": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "nombre_personnes": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                }
            ),

            "present": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),

            "remarque": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Remarque éventuelle...",
                }
            ),
        }

        labels = {

            "table": "Table de réception",

            "nom_invite": "Nom de l'invité",

            "telephone": "Téléphone",

            "type_invitation": "Type d'invitation",

            "nombre_personnes": "Nombre de personnes",

            "present": "Présent",

            "remarque": "Remarque",
        }


class InvitationPresenceForm(forms.ModelForm):

    class Meta:

        model = Invitation

        fields = [
            "present",
        ]

        widgets = {

            "present": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input",
                }
            ),
        }

        labels = {

            "present": "Présent",
        }