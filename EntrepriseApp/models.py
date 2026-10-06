import random
import string

from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager
# Create your models here.

class UtilisateurManager(UserManager):
    def create_superuser(self,username,email=None,password=None,**extra_fields):
        extra_fields.setdefault('role','admin')
        return super().create_superuser(username,email,password,**extra_fields)

class Utilisateur(AbstractUser):
    ROLE_CHOICES=[
        ('chargeur','Chargeur'),
        ('transporteur','Transporteur'),
        ('admin','Administrateur'),
    ]
    user_id=models.CharField(max_length=8,primary_key=True,editable=False)
    email=models.EmailField(unique=True)
    telephone=models.CharField(max_length=15,blank=True,null=True)
    role=models.CharField(max_length=20,choices=ROLE_CHOICES)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    objects=UtilisateurManager()

    def save(self,*args,**kwargs):
        if not self.user_id:
            self.user_id=self.generer_user_id()
        super().save(*args,**kwargs)

    @staticmethod
    def generer_user_id():
        while True:
            user_id=''.join(random.choices(string.ascii_uppercase+string.digits,k=8))
            if not Utilisateur.objects.filter(user_id=user_id).exists():
                return user_id

class Entreprise(models.Model):
    TYPE_CHOICES=[
        ('chargeur','Chargeur'),
        ('transporteur','Transporteur'),
    ]
    raison_sociale=models.CharField(max_length=100)
    matricule_fiscal=models.CharField(max_length=17,unique=True)
    type_entreprise=models.CharField(max_length=20,choices=TYPE_CHOICES)
    adresse=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    utilisateur=models.OneToOneField(Utilisateur,on_delete=models.CASCADE,related_name='entreprise')
