# 🎟 CongressHub

> Plataforma web para gerenciamento de eventos e congressos, com autenticação de usuários e controle de acesso.

---

## 🌐 Demo

🔗 https://plataforma-congresso.vercel.app

---

## 📸 Preview

<p align="center">
  <img src="./preview.png" width="800"/>
</p>

---

## ✨ Funcionalidades

### 👤 Usuário
- Cadastro e login
- Visualização de eventos
- Detalhes de cada evento
- Adição ao carrinho

### 🛠️ Organizador
- Criação de eventos
- Gerenciamento de eventos
- Painel exclusivo

---

## 🔐 Segurança

- Proteção CSRF
- Autenticação de usuários
- Sessões seguras (HTTPS)
- Admin protegido (Django)

---

## 🛠️ Tecnologias

- Python / Django  
- HTML / Tailwind CSS  
- JavaScript  
- SQLite / PostgreSQL  
- Whitenoise  
- Render  

---

## 🧱 Arquitetura

- Backend com Django  
- Frontend com templates  
- Organização modular  
- Deploy configurado  

---

## ⚙️ Como rodar

```bash
git clone https://github.com/nataliarmorais/congresshub.git
cd congresshub/backend

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
