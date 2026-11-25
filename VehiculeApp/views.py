from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import VehiculeForm
from .models import Vehicule


class VehiculeListView(ListView):
    model = Vehicule
    template_name = 'vehicules/liste.html'
    context_object_name = 'vehicules'

    def get_queryset(self):
        return (
            Vehicule.objects
            .select_related('entreprise')
            .order_by('-created_at')
        )


class VehiculeCreateView(LoginRequiredMixin, CreateView):
    model = Vehicule
    form_class = VehiculeForm
    template_name = 'vehicules/form.html'
    success_url = reverse_lazy('Vehicules:liste')

    def form_valid(self, form):
        messages.success(self.request, "Véhicule créé avec succès.")
        return super().form_valid(form)


class VehiculeUpdateView(LoginRequiredMixin, UpdateView):
    model = Vehicule
    form_class = VehiculeForm
    template_name = 'vehicules/form.html'
    success_url = reverse_lazy('Vehicules:liste')

    def form_valid(self, form):
        messages.success(self.request, f"Véhicule {self.object.immatriculation} modifié avec succès.")
        return super().form_valid(form)


class VehiculeDeleteView(LoginRequiredMixin, DeleteView):
    model = Vehicule
    template_name = 'vehicules/confirm_delete.html'
    context_object_name = 'vehicule'
    success_url = reverse_lazy('Vehicules:liste')

    def form_valid(self, form):
        messages.success(self.request, f"Véhicule {self.object.immatriculation} supprimé.")
        return super().form_valid(form)
