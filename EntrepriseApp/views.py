from django.contrib import messages
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import EntrepriseForm, EntrepriseUpdateForm
from .models import Entreprise


class EntrepriseListView(ListView):
    model = Entreprise
    template_name = 'entreprises/liste.html'
    context_object_name = 'entreprises'

    def get_queryset(self):
        return Entreprise.objects.select_related('utilisateur').order_by('raison_sociale')


class EntrepriseDetailView(DetailView):
    model = Entreprise
    template_name = 'entreprises/detail.html'
    context_object_name = 'entreprise'

    def get_queryset(self):
        return Entreprise.objects.select_related('utilisateur')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['vehicules'] = self.object.vehicules.order_by('immatriculation')
        context['expeditions'] = self.object.expeditions.order_by('-created_at')
        return context


class EntrepriseCreateView(CreateView):
    model = Entreprise
    form_class = EntrepriseForm
    template_name = 'entreprises/form.html'

    def form_valid(self, form):
        messages.success(self.request, "Entreprise créée avec succès.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('entreprises:detail', args=[self.object.pk])


class EntrepriseUpdateView(UpdateView):
    model = Entreprise
    form_class = EntrepriseUpdateForm
    template_name = 'entreprises/form.html'

    def form_valid(self, form):
        messages.success(self.request, f"Entreprise {self.object.raison_sociale} modifiée avec succès.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('entreprises:detail', args=[self.object.pk])


class EntrepriseDeleteView(DeleteView):
    model = Entreprise
    template_name = 'entreprises/confirm_delete.html'
    context_object_name = 'entreprise'
    success_url = reverse_lazy('entreprises:liste')

    def form_valid(self, form):
        messages.success(self.request, f"Entreprise {self.object.raison_sociale} supprimée.")
        return super().form_valid(form)
