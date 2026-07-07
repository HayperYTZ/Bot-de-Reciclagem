from difflib import get_close_matches
import unicodedata


CATEGORIES = {
    "reciclaveis": {"emoji": "♻️", "nome": "Recicláveis"},
    "perigosos": {"emoji": "☣️", "nome": "Perigosos"},
    "organicos": {"emoji": "🍎", "nome": "Orgânicos"},
    "plasticos": {"emoji": "🧴", "nome": "Plásticos"},
    "metais": {"emoji": "📦", "nome": "Metais"},
}

CATEGORY_ALIASES = {
    "reciclavel": "reciclaveis",
    "reciclaveis": "reciclaveis",
    "perigoso": "perigosos",
    "perigosos": "perigosos",
    "organico": "organicos",
    "organicos": "organicos",
    "plastico": "plasticos",
    "plasticos": "plasticos",
    "metal": "metais",
    "metais": "metais",
}

ITEMS = {
    "papel": {
        "nome": "papel",
        "categoria": "reciclaveis",
        "tempo": "3 a 6 meses",
        "dica": "Separe para reciclagem sempre que estiver limpo e seco.",
    },
    "papelao": {
        "nome": "papelao",
        "categoria": "reciclaveis",
        "tempo": "cerca de 2 meses",
        "dica": "Dobre as caixas para ocupar menos espaco na coleta seletiva.",
    },
    "jornal": {
        "nome": "jornal",
        "categoria": "reciclaveis",
        "tempo": "2 a 6 semanas",
        "dica": "Pode ser reciclado junto com outros papeis secos.",
    },
    "casca de banana": {
        "nome": "casca de banana",
        "categoria": "organicos",
        "tempo": "2 a 12 meses",
        "dica": "Quando possivel, coloque em uma composteira.",
    },
    "casca de fruta": {
        "nome": "casca de fruta",
        "categoria": "organicos",
        "tempo": "2 a 12 meses",
        "dica": "Residuos organicos podem virar adubo por compostagem.",
    },
    "tecido de algodao": {
        "nome": "tecido de algodao",
        "categoria": "reciclaveis",
        "tempo": "1 a 5 meses",
        "dica": "Doe, reaproveite ou descarte em pontos de coleta textil.",
    },
    "roupa de poliester": {
        "nome": "roupa de poliester",
        "categoria": "plasticos",
        "tempo": "20 a 200 anos",
        "dica": "Priorize doacao, conserto e reaproveitamento antes do descarte.",
    },
    "madeira pintada": {
        "nome": "madeira pintada",
        "categoria": "perigosos",
        "tempo": "cerca de 13 anos",
        "dica": "Tinta e verniz podem contaminar o solo; descarte em local adequado.",
    },
    "bituca de cigarro": {
        "nome": "bituca de cigarro",
        "categoria": "perigosos",
        "tempo": "1 a 5 anos",
        "dica": "Nunca jogue no chao; a bituca libera substancias toxicas.",
    },
    "chiclete": {
        "nome": "chiclete",
        "categoria": "plasticos",
        "tempo": "cerca de 5 anos",
        "dica": "Embrulhe e descarte no lixo comum.",
    },
    "lata de aco": {
        "nome": "lata de aco",
        "categoria": "metais",
        "tempo": "cerca de 10 anos",
        "dica": "Lave rapidamente e envie para reciclagem.",
    },
    "sacola plastica": {
        "nome": "sacola plastica",
        "categoria": "plasticos",
        "tempo": "10 a 20 anos",
        "dica": "Reutilize e prefira sacolas retornaveis.",
    },
    "garrafa pet": {
        "nome": "garrafa PET",
        "categoria": "plasticos",
        "tempo": "mais de 400 anos",
        "dica": "Amasse, tampe e descarte na coleta seletiva.",
    },
    "isopor": {
        "nome": "isopor",
        "categoria": "plasticos",
        "tempo": "mais de 400 anos",
        "dica": "Alguns pontos reciclam isopor limpo; verifique na sua cidade.",
    },
    "fralda descartavel": {
        "nome": "fralda descartavel",
        "categoria": "plasticos",
        "tempo": "450 a 600 anos",
        "dica": "Feche bem antes de descartar no lixo comum.",
    },
    "lata de aluminio": {
        "nome": "lata de aluminio",
        "categoria": "metais",
        "tempo": "200 a 500 anos",
        "dica": "Aluminio e muito reciclavel; envie para coleta seletiva.",
    },
    "pilha": {
        "nome": "pilha",
        "categoria": "perigosos",
        "tempo": "100 a 500 anos",
        "dica": "Leve a pontos de coleta de pilhas e baterias.",
    },
    "bateria": {
        "nome": "bateria",
        "categoria": "perigosos",
        "tempo": "100 a 500 anos",
        "dica": "Descarte apenas em ponto de coleta especifico.",
    },
    "vidro": {
        "nome": "vidro",
        "categoria": "reciclaveis",
        "tempo": "mais de 4.000 anos",
        "dica": "Embale cacos com seguranca e descarte para reciclagem.",
    },
}

ALIASES = {
    "caixa de papelao": "papelao",
    "caixa": "papelao",
    "papel higienico": "papel",
    "folha de papel": "papel",
    "casca banana": "casca de banana",
    "fruta": "casca de fruta",
    "algodao": "tecido de algodao",
    "tecido": "tecido de algodao",
    "roupa": "roupa de poliester",
    "cigarro": "bituca de cigarro",
    "bituca": "bituca de cigarro",
    "goma de mascar": "chiclete",
    "lata": "lata de aluminio",
    "latinha": "lata de aluminio",
    "aluminio": "lata de aluminio",
    "sacola": "sacola plastica",
    "plastico": "garrafa pet",
    "garrafa plastica": "garrafa pet",
    "garrafa de plastico": "garrafa pet",
    "pet": "garrafa pet",
    "eps": "isopor",
    "fralda": "fralda descartavel",
    "pilhas": "pilha",
    "baterias": "bateria",
    "garrafa de vidro": "vidro",
}


def normalize(text):
    normalized = unicodedata.normalize("NFKD", text.lower().strip())
    without_accents = "".join(
        character for character in normalized if not unicodedata.combining(character)
    )
    return " ".join(without_accents.split())


def find_item(search_text):
    query = normalize(search_text)
    if not query:
        return None

    item_key = ALIASES.get(query, query)

    if item_key in ITEMS:
        return ITEMS[item_key]

    for key, item in ITEMS.items():
        if query in key or query in normalize(item["nome"]):
            return item

    return None


def suggest_items(search_text, limit=3):
    query = normalize(search_text)
    if not query:
        return []

    options = sorted(set(ITEMS.keys()) | set(ALIASES.keys()))
    matches = get_close_matches(query, options, n=limit, cutoff=0.45)
    suggestions = []

    for match in matches:
        item_key = ALIASES.get(match, match)
        item_name = ITEMS[item_key]["nome"]
        if item_name not in suggestions:
            suggestions.append(item_name)

    return suggestions


def find_category(search_text):
    for key, category in CATEGORIES.items():
        if category["emoji"] in search_text:
            return key

    query = normalize(search_text)
    if not query:
        return None

    category_key = CATEGORY_ALIASES.get(query, query)
    if category_key in CATEGORIES:
        return category_key

    for key, category in CATEGORIES.items():
        if query in normalize(category["nome"]):
            return key

    return None


def category_label(category_key):
    category = CATEGORIES[category_key]
    return f"{category['emoji']} {category['nome']}"


def format_categories():
    return "\n".join(
        f"{category_label(key)} - use `{key}`" for key in CATEGORIES
    )


def list_items():
    return [item["nome"] for item in ITEMS.values()]


def list_items_by_category(category_key):
    return [
        item["nome"]
        for item in ITEMS.values()
        if item["categoria"] == category_key
    ]


def format_items_by_category():
    lines = []

    for category_key in CATEGORIES:
        items = sorted(list_items_by_category(category_key))
        if items:
            lines.append(f"{category_label(category_key)}: {', '.join(items)}")

    return "\n".join(lines)


def format_category_items(category_key):
    items = sorted(list_items_by_category(category_key))
    if not items:
        return f"{category_label(category_key)}: nenhum item cadastrado."

    return f"{category_label(category_key)}: {', '.join(items)}"


def format_item_response(item):
    return (
        f"Item: **{item['nome']}**\n"
        f"Categoria: **{category_label(item['categoria'])}**\n"
        f"Tempo aproximado de decomposicao: **{item['tempo']}**\n"
        f"Dica: {item['dica']}"
    )
