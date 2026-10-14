from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Utilisateur, Entreprise
# Register your models here.

@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
    list_display = ('user_id', 'username', 'email', 'role', 'first_name', 'last_name', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_active')
    list_editable = ('first_name', 'last_name')
    search_fields = ('user_id', 'username', 'email')
    ordering = ('user_id',)
    list_per_page = 10
    date_hierarchy = 'created_at'
    

@admin.register(Entreprise)
class EntrepriseAdmin(admin.ModelAdmin):
    list_display = ('raison_sociale', 'matricule_fiscal', 'type_entreprise', 'utilisateur')
    search_fields = ('raison_sociale', 'matricule_fiscal', 'utilisateur__username')
    list_filter = ('type_entreprise',)
    list_per_page = 10
    date_hierarchy = 'created_at'
    list_editable = ('type_entreprise',)
