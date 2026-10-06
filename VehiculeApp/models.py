from django.db import models

# Create your models here.
class Vehicule(models.Model):
    TYPE_CHOICES=[
        ('camionnette','Camionnette'),
        ('fourgon','Fourgon'),
        ('camion_porteur','Camion porteur'),
        ('semi_remorque','Semi-remorque'),
    ]
    immatriculation=models.CharField(max_length=20,unique=True)
    type_vehicule=models.CharField(max_length=20,choices=TYPE_CHOICES)
    capacite_kg=models.PositiveIntegerField()
    disponible=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    entreprise=models.ForeignKey('EntrepriseApp.Entreprise',on_delete=models.CASCADE,related_name='vehicules',limit_choices_to={'type_entreprise':'transporteur'})
