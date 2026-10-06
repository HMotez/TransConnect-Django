import random
import string

from django.db import models

# Create your models here.
class Expedition(models.Model):
    STATUT_CHOICES=[
        ('publiee','Publiée'),
        ('attribuee','Attribuée'),
        ('en_cours','En cours'),
        ('livree','Livrée'),
        ('annulee','Annulée'),
    ]
    reference=models.CharField(max_length=20,unique=True,editable=False)
    ville_depart=models.CharField(max_length=50)
    ville_arrivee=models.CharField(max_length=50)
    poids_kg=models.DecimalField(max_digits=10,decimal_places=2)
    date_souhaitee=models.DateField()
    description=models.TextField(blank=True,null=True)
    statut=models.CharField(max_length=20,choices=STATUT_CHOICES,default='publiee')
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    entreprise=models.ForeignKey('EntrepriseApp.Entreprise',on_delete=models.CASCADE,related_name='expeditions',limit_choices_to={'type_entreprise':'chargeur'})

    def save(self,*args,**kwargs):
        if not self.reference:
            self.reference=self.generer_reference()
        super().save(*args,**kwargs)

    @staticmethod
    def generer_reference():
        while True:
            reference='EXP-'+''.join(random.choices(string.ascii_uppercase+string.digits,k=8))
            if not Expedition.objects.filter(reference=reference).exists():
                return reference
