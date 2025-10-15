from django.contrib import admin
from .models import Categoria, Receta # Importa tus modelos

# Registra los modelos para que aparezcan en el panel de admin
admin.site.register(Categoria)
admin.site.register(Receta)