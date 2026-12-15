#!/bin/sh
# Development start-up: build assets, apply migrations, then run the development server.
# Production never migrates automatically (docs/DEPLOYMENT.md).
set -eu

tailwindcss --input assets/css/app.css --output static/css/app.css --minify
python manage.py compilemessages --ignore=.venv --verbosity 0
python manage.py migrate --noinput
exec python manage.py runserver 0.0.0.0:8000
