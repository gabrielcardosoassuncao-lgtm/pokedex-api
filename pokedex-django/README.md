# Pokédex Django

Pokédex feita com **Django** que consome a **PokeAPI** para listar e detalhar Pokémon.

## O que o projeto faz
- Lista os Pokémon com a arte oficial, em páginas de 24
- Busca por nome ou número (ex.: `pikachu` ou `25`)
- Página de detalhes com tipos, altura, peso, habilidades e barras de status base
- Página `/sobre/` com as respostas para as perguntas do professor

## Respostas para o professor
1. **Qual é a página principal?** A rota `/` (view `home` em `pokedex/views.py`, template `pokedex/templates/pokedex/home.html`).
2. **Onde o código chama a API?** Em `pokedex/views.py`, nas views `home` (lista) e `detalhe` (um Pokémon) — linhas com `requests.get`, marcadas com `<<< CHAMADA DA API`.
3. **Qual API?** PokeAPI — https://pokeapi.co/ (gratuita, sem chave). Endpoint: `/api/v2/pokemon`.
4. **O que o projeto faz?** É uma Pokédex com listagem paginada, busca e página de detalhes.

## Como rodar
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Abra http://127.0.0.1:8000/

## Tecnologias
Python, Django, requests, HTML/CSS (sem frameworks de front-end).
