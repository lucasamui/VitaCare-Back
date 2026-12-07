#!/usr/bin/env bash
# Build do deploy no Render (veja render.yaml)
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input

# cria o usuário da demonstração a partir das variáveis DJANGO_SUPERUSER_* (se ainda não existir)
if [ -n "$DJANGO_SUPERUSER_USERNAME" ]; then
  python manage.py createsuperuser --no-input || true
fi
