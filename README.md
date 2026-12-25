# Curso Django: Receitas

Projeto de estudo para aprender os fundamentos do [Django](https://www.djangoproject.com/), construindo aos poucos um site de receitas.

> 🚧 Em desenvolvimento. Por enquanto há apenas a página inicial com o cabeçalho.

## O que já foi praticado

- Criação do projeto e do app `receitas`
- Rotas com `path` e `include`
- View em função, enviando contexto para o template
- Templates com variáveis e `include` de partials
- Diretório global de templates (`base_templates`)
- `SECRET_KEY` fora do código, em um arquivo `.env`

## Tecnologias

- Python 3.10+
- Django 5.2
- SQLite
- python-decouple (variáveis de ambiente)
- HTML, CSS e Font Awesome

## Como rodar

```bash
git clone https://github.com/Kauan-Santos-Souza-Dev/curso-django.git
cd curso-django

python -m venv venv
source venv/bin/activate      # Linux/macOS
# venv\Scripts\activate       # Windows

pip install -r requirements.txt

cp .env.example .env          # Linux/macOS
# copy .env.example .env      # Windows
# Gere uma chave e coloque em SECRET_KEY no arquivo .env
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"

python manage.py migrate
python manage.py runserver
```

Depois, acesse http://127.0.0.1:8000/

## Estrutura

```
curso-django/
├── base_templates/   # templates globais
├── projeto/          # configurações e rotas principais
├── receitas/         # app de receitas (views, rotas, templates)
└── manage.py
```



## Autor

Feito por [Kauan Santos Souza](https://github.com/Kauan-Santos-Souza-Dev).