web: cd backend && python manage.py migrate --noinput && python manage.py collectstatic --noinput && gunicorn plataforma.wsgi --bind 0.0.0.0:$PORT --workers 2 --threads 4 --timeout 120 --capture-output --access-logfile - --error-logfile - --log-level debug
release: cd backend && python manage.py migrate
