from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre")

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"


class Receta(models.Model):
    nombre = models.CharField(max_length=200, verbose_name="Nombre")
    preparacion = models.TextField(verbose_name="Preparación")
    imagen = models.ImageField(upload_to='recetas/', null=True, blank=True, verbose_name="Imagen")
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, verbose_name="Categoría")

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Receta"
        verbose_name_plural = "Recetas"