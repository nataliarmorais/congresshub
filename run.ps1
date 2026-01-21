# Ativa o ambiente virtual
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1

# Entra no backend
Set-Location backend

# Sobe o servidor sempre na mesma porta
python manage.py runserver 8000
