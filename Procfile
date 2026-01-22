web: cd backend && python manage.py collectstatic --noinput && gunicorn plataforma.wsgi --bind 0.0.0.0:$PORT
release: cd backend && python manage.py migrate
