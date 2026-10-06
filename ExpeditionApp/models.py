from django.db import models

# Create your models here.
class Expedition(models.Model):
    reference=models.CharField(max_length=20,unique=True)
    ville_depart=models.CharField(max_length=50)
    ville_arrivee=models.CharField(max_length=50)
    poids_kg=models.DecimalField(max_digits=10,decimal_places=2)
    date_souhaite=models.DateField()
    description=models.TextField(blank=True,null=True)
    status=models.CharField(max_length=20,choices=[('publiée','Publiée'),('attribuée','Attribuée'),('en cours','En cours'),('livrée','Livrée'),('annulée','Annulée')],default='publiée')
    created_at=models.DateField(auto_now_add=True)
    update_at=models.DateField(auto_now=True)
    entreprise=models.ForeignKey('EntrepriseApp.Entreprise',on_delete=models.CASCADE,related_name='expeditions')

