# recetas/urls.py (El archivo principal)

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# CORRECCIÓN: Importamos la vista desde tu app 'evaluacion'
from evaluacion.views import RecetaListView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Ruta raíz del sitio web
    path('', RecetaListView.as_view(), name='inicio'), 
    
    # CORRECCIÓN: Incluimos las URLs de la app 'evaluacion'
    # Es buena práctica que el prefijo coincida con el nombre de la app
    path('evaluacion/', include('evaluacion.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)