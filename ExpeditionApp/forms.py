from django import forms
from EntrepriseApp.models import Entreprise
from .models import Expedition


class ExpeditionForm(forms.ModelForm):
    class Meta:
        model = Expedition
        # reference : générée automatiquement / statut : géré par les offres (règle 5)
        fields = ['entreprise', 'ville_depart', 'ville_arrivee', 'poids_kg', 'date_souhaitee', 'description']
        widgets = {
            'date_souhaitee': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Seules les entreprises de type chargeur peuvent publier une expédition
        self.fields['entreprise'].queryset = Entreprise.objects.filter(type_entreprise='chargeur')
