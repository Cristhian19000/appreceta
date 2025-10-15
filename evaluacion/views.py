# recetas/views.py
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Receta, Categoria

# Vistas para el modelo Receta
class RecetaListView(ListView):
    model = Receta
    template_name = 'recetas/receta_list.html'
    context_object_name = 'recetas'

class RecetaDetailView(DetailView):
    model = Receta
    template_name = 'recetas/receta_detail.html'

class RecetaCreateView(CreateView):
    model = Receta
    fields = ['nombre', 'preparacion', 'imagen', 'categoria']
    template_name = 'recetas/receta_form.html'
    success_url = reverse_lazy('receta-list')

class RecetaUpdateView(UpdateView):
    model = Receta
    fields = ['nombre', 'preparacion', 'imagen', 'categoria']
    template_name = 'recetas/receta_form.html'
    success_url = reverse_lazy('receta-list')

class RecetaDeleteView(DeleteView):
    model = Receta
    template_name = 'recetas/receta_confirm_delete.html'
    success_url = reverse_lazy('receta-list')

# Vistas para el modelo Categoria
class CategoriaListView(ListView):
    model = Categoria
    template_name = 'recetas/categoria_list.html'
    context_object_name = 'categorias'

class CategoriaCreateView(CreateView):
    model = Categoria
    fields = ['nombre']
    template_name = 'recetas/categoria_form.html'
    success_url = reverse_lazy('categoria-list')

class CategoriaUpdateView(UpdateView):
    model = Categoria
    fields = ['nombre']
    template_name = 'recetas/categoria_form.html'
    success_url = reverse_lazy('categoria-list')

class CategoriaDeleteView(DeleteView):
    model = Categoria
    template_name = 'recetas/categoria_confirm_delete.html'
    success_url = reverse_lazy('categoria-list')