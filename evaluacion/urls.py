# recetas/urls.py (¡Archivo nuevo!)
from django.urls import path
from .views import (
    RecetaListView,
    RecetaDetailView,
    RecetaCreateView,
    RecetaUpdateView,
    RecetaDeleteView,
    CategoriaListView,
    CategoriaCreateView,
    CategoriaUpdateView,
    CategoriaDeleteView,
)

urlpatterns = [
    # URLs para Recetas
    path('', RecetaListView.as_view(), name='receta-list'),
    path('<int:pk>/', RecetaDetailView.as_view(), name='receta-detail'),
    path('crear/', RecetaCreateView.as_view(), name='receta-create'),
    path('<int:pk>/editar/', RecetaUpdateView.as_view(), name='receta-update'),
    path('<int:pk>/eliminar/', RecetaDeleteView.as_view(), name='receta-delete'),

    # URLs para Categorías
    path('categorias/', CategoriaListView.as_view(), name='categoria-list'),
    path('categorias/crear/', CategoriaCreateView.as_view(), name='categoria-create'),
    path('categorias/<int:pk>/editar/', CategoriaUpdateView.as_view(), name='categoria-update'),
    path('categorias/<int:pk>/eliminar/', CategoriaDeleteView.as_view(), name='categoria-delete'),
]