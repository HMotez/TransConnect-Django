from django.contrib import admin, messages
from .models import Expedition
# Register your models here.


from django.utils import timezone
class EnretardFilter(admin.SimpleListFilter):
    title = 'en retard'
    parameter_name = 'en_retard'
    def lookups(self, request, model_admin):
        return [('oui', 'Oui'), ('non', 'Non')]
    def queryset(self, request, queryset):
        if self.value() == 'oui':
            return queryset.filter(statut='publiee',date_souhaitee__lt=timezone.now().date())
        if self.value() == 'non':
            return queryset.exclude(statut='publiee',date_souhaitee__lt=timezone.now().date())
        return queryset


@admin.register(Expedition)
class ExpeditionAdmin(admin.ModelAdmin):
    list_display = ('reference', 'ville_depart', 'ville_arrivee', 'poids_kg', 'date_souhaitee', 'statut', 'entreprise')
    list_filter = ('statut', 'date_souhaitee',EnretardFilter)
    search_fields = ('reference', 'ville_depart', 'ville_arrivee', 'entreprise__raison_sociale')
    list_per_page = 10
    date_hierarchy = 'date_souhaitee'
    fieldsets = (
        ('Informations general', {'fields': ('reference', 'entreprise', 'statut')}),
        ('Expedition Info', {'fields': ('ville_depart', 'ville_arrivee', 'poids_kg', 'date_souhaitee', 'description')}),
        ('Date', {'fields': ('created_at', 'updated_at')})
    )
    readonly_fields = ('reference', 'created_at', 'updated_at')

    actions = ['make_it_livree']
    @admin.action(description='Marquer les expéditions sélectionnées comme livrées')
    def make_it_livree(self,req,queryset):
        liste= queryset.filter(statut='en_cours')
        list_ignored=queryset.exclude(statut='en_cours').count()
        errors=[]
        nbr_success=0
        for expedition in liste:
            expedition.statut='livree'
            try:
                expedition.save()
                nbr_success += 1
            except:
                errors.append(f"{expedition.reference} : Erreur lors de la mise à jour du statut.")

        if nbr_success>0:
            self.message_user(req,f"{nbr_success} expédition(s) ont été mises à jour avec succès.",messages.SUCCESS)
        if list_ignored>0:
            self.message_user(req,f"{list_ignored} expédition(s) ont été ignorées car elles n'étaient pas en cours.",messages.WARNING)
        for e in errors:
            self.message_user(req,e,messages.ERROR)