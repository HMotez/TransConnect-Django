from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class Utilisteur(AbstractUser):
    user_id=models.CharField(max_length=10,primary_key=True,editable=False)
    email=models.EmailField(unique=True)
    telephone=models.CharField(max_length=15,blank=True,null=True)
    role=models.CharField(max_length=20,choices=[('chargeur','Chargeur'),('transporteur','Transporteur'),('admin','Administrateur')])
    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)

class Entreprise(models.Model):
    raison_social=models.CharField(max_length=100)
    matricule_fiscal=models.CharField(max_length=17,unique=True)
    type_entreprise=models.CharField(max_length=20,choices=[('chargeur','Chargeur'),('transporteur','Transporteur')],default='chargeur')
    adresse=models.TextField()
    created_at=models.DateField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)
    gerant=models.OneToOneField(Utilisteur,on_delete=models.CASCADE,related_name='entreprise')

