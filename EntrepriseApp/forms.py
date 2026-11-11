from django import forms
from .models import Entreprise, Utilisateur


class EntrepriseForm(forms.ModelForm):
    """Création : tous les champs métier, liste explicite (jamais '__all__')."""
    class Meta:
        model = Entreprise
        fields = ['raison_sociale', 'matricule_fiscal', 'type_entreprise', 'adresse', 'utilisateur']
        widgets = {'adresse': forms.Textarea(attrs={'rows': 1})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # OneToOne : ne proposer que les utilisateurs qui n'ont pas encore d'entreprise
        self.fields['utilisateur'].queryset = Utilisateur.objects.filter(entreprise__isnull=True).order_by('username')


class EntrepriseUpdateForm(forms.ModelForm):
    """Modification : type_entreprise et utilisateur ne sont plus modifiables.

    - type_entreprise : passer un transporteur en chargeur casserait ses véhicules et ses offres
    - utilisateur     : clé d'appartenance, fixée à la création
    """
    class Meta:
        model = Entreprise
        fields = ['raison_sociale', 'matricule_fiscal', 'adresse']
        widgets = {'adresse': forms.Textarea(attrs={'rows': 1})}
