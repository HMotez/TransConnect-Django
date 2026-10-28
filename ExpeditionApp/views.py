from django.http import request
from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView
from ExpeditionApp.models import Expedition
from .models import Expedition
# Create your views here.
""""
def liste_expeditions(request):
    expeditions = (
        Expedition.objects
        .filter(statut='publiee')
        .select_related('entreprise')
        .order_by('-created_at')
        )
    return render(request, 'expeditions/liste.html', {'expeditions': expeditions})
"""
class ExpeditionListView(ListView):
    model = Expedition
    template_name = 'expeditions/liste.html'
    context_object_name = 'expeditions'

  






def detail_expedition(request, reference):
    expedition = get_object_or_404(Expedition, reference=reference)
    offres = (
        expedition.offres
        .select_related('transporteur', 'vehicule')
        .order_by('-date_proposition')
    )
    return render(request,'expeditions/detail.html',{'expedition': expedition, 'offres': offres},
)