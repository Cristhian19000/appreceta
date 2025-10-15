#!/usr/bin/env bash
# Script de construcción para Django en Render

set -o errexit  # Detiene la ejecución si ocurre un error

# Instalar dependencias
pip install -r requirements.txt

# Recolectar archivos estáticos
python manage.py collectstatic --noinput

# Aplicar migraciones
python manage.py migrate --noinput
