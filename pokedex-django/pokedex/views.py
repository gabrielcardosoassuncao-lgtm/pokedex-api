"""
PROJETO 2: Pokédex Django
Pokédex em Django que lista e detalha Pokémon usando a PokeAPI.

=============================================================================
 RESPOSTAS PARA O PROFESSOR (também aparecem em /sobre/ e no README.md)
=============================================================================
"""
import math
from urllib.parse import quote

import requests
from django.http import Http404
from django.shortcuts import redirect, render

# ---- PERGUNTA 3: QUAL API? -> PokeAPI (gratuita, sem chave) -----------------
API_URL = "https://pokeapi.co/api/v2/pokemon"
POR_PAGINA = 24

RESPOSTAS = {
    "1) Qual é a página principal do projeto?":
        "A rota '/' (view `home` neste arquivo, template pokedex/home.html): "
        "a Pokédex, uma grade paginada de Pokémon com campo de busca.",
    "2) Onde o código chama a API?":
        "Neste arquivo (pokedex/views.py): na view `home` (lista paginada) e na view "
        "`detalhe` (um Pokémon), nas linhas com `requests.get(...)` marcadas com "
        "'<<< CHAMADA DA API'.",
    "3) Qual API você está usando?":
        "PokeAPI (https://pokeapi.co/), gratuita e sem chave. Endpoint usado: /api/v2/pokemon.",
    "4) O que o projeto faz?":
        "É uma Pokédex: mostra os Pokémon em páginas com a arte oficial, permite buscar "
        "por nome ou número e abre uma página de detalhes com tipos, altura, peso, "
        "habilidades e status base (HP, ataque, defesa...).",
}


def _arte(pokemon_id):
    """URL da arte oficial do Pokémon (repositório de sprites da PokeAPI)."""
    return ("https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/"
            f"pokemon/other/official-artwork/{pokemon_id}.png")


def home(request):
    """PÁGINA PRINCIPAL do projeto (rota '/')."""
    busca = request.GET.get("busca", "").strip().lower().replace("/", "")
    if busca:
        return redirect("detalhe", nome=busca)

    try:
        pagina = max(int(request.GET.get("pagina", 1)), 1)
    except ValueError:
        pagina = 1

    contexto = {"pagina": pagina, "pokemons": [], "total_paginas": 0, "erro": None}
    try:
        resp = requests.get(  # <<< CHAMADA DA API (lista paginada)
            API_URL,
            params={"limit": POR_PAGINA, "offset": (pagina - 1) * POR_PAGINA},
            timeout=10,
        )
        resp.raise_for_status()
        dados = resp.json()
        for item in dados["results"]:
            pokemon_id = int(item["url"].rstrip("/").split("/")[-1])
            contexto["pokemons"].append(
                {"id": pokemon_id, "nome": item["name"], "imagem": _arte(pokemon_id)}
            )
        contexto["total_paginas"] = math.ceil(dados["count"] / POR_PAGINA)
    except requests.RequestException:
        contexto["erro"] = "Não foi possível falar com a PokeAPI agora. Tente novamente em instantes."

    contexto["anterior"] = pagina - 1 if pagina > 1 else None
    contexto["proxima"] = pagina + 1 if pagina < contexto["total_paginas"] else None
    return render(request, "pokedex/home.html", contexto)


def detalhe(request, nome):
    """Detalhes de um Pokémon (aceita nome ou número)."""
    try:
        resp = requests.get(f"{API_URL}/{quote(nome.lower())}", timeout=10)  # <<< CHAMADA DA API (detalhe)
    except requests.RequestException:
        return render(request, "pokedex/detalhe.html",
                      {"erro": "Não foi possível falar com a PokeAPI agora."}, status=503)
    if resp.status_code == 404:
        raise Http404("Pokémon não encontrado")
    resp.raise_for_status()
    d = resp.json()

    pokemon = {
        "id": d["id"],
        "nome": d["name"],
        "imagem": _arte(d["id"]),
        "tipos": [t["type"]["name"] for t in d["types"]],
        "altura": d["height"] / 10,   # decímetros -> metros
        "peso": d["weight"] / 10,     # hectogramas -> kg
        "habilidades": [a["ability"]["name"] for a in d["abilities"]],
        "stats": [{"nome": s["stat"]["name"], "valor": s["base_stat"]} for s in d["stats"]],
    }
    return render(request, "pokedex/detalhe.html", {"pokemon": pokemon})


def sobre(request):
    """Mostra as respostas para as perguntas do professor."""
    return render(request, "pokedex/sobre.html", {"respostas": RESPOSTAS})
