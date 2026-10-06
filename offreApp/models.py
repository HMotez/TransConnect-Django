from django.db import models

# Create your models here.
class Offre(models.Model):
    prix=models.DecimalField(max_digits=10,decimal_places=2)
    delai_jours=models.PositiveIntegerField()
    status=models.CharField(max_length=20,choices=[
        ('proposee ','Proposée '),
        ('acceptée','Acceptée'),
        ('refusée','Refusée'),
        ('retirée','Retirée')],default='proposee ')
    date_proposition=models.DateField(auto_now_add=True)
    created_at=models.DateField(auto_now_add=True)
    update_at=models.DateField(auto_now=True)
    expedition=models.ForeignKey('ExpeditionApp.Expedition',on_delete=models.CASCADE,related_name='offres')
    transporteur=models.ForeignKey('EntrepriseApp.Entreprise',on_delete=models.CASCADE,related_name='offres')
    vehicule=models.ForeignKey('VehiculeApp.Vehicule',on_delete=models.CASCADE,related_name='offres')
