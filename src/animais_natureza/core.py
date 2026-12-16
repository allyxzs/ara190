"""ARA 190 — Animais & Natureza: núcleo puro (comportamento animal e
observação respeitosa), sem rede e sem dependências."""
from __future__ import annotations

import math
from collections import Counter

VERSAO = "1.0.0"
PORTA = 1900

# Distância mínima recomendada (m) por grupo, para observar sem estressar.
DISTANCIA_MINIMA = {
    "ave": 25,
    "mamifero": 50,
    "mamífero": 50,
    "reptil": 15,
    "réptil": 15,
    "anfibio": 5,
    "anfíbio": 5,
    "inseto": 2,
    "peixe": 10,
    "aracnideo": 3,
    "aracnídeo": 3,
}

COMPORTAMENTOS = {
    "alimentacao": "forrageio/alimentação — observe o que come e como captura",
    "alimentação": "forrageio/alimentação — observe o que come e como captura",
    "descanso": "descanso — energia poupada; não acorde nem aproxime",
    "deslocamento": "deslocamento — anote direção, ritmo e destino provável",
    "vocalizacao": "vocalização — canto/chamado pode marcar território ou alerta",
    "vocalização": "vocalização — canto/chamado pode marcar território ou alerta",
    "cuidado parental": "cuidado parental — filhotes por perto: distância redobrada",
    "corte": "corte/reprodução — exibições, danças e disputas ritualizadas",
    "alerta": "alerta — postura tensa, olhar fixo: você foi notado, recue",
    "brincadeira": "brincadeira — treino de habilidades sociais e motoras",
}

PEGADAS = {
    "onça-pintada": "almofada grande (~9–11 cm de largura), 4 dedos sem garras marcadas (garras retráteis), formato arredondado.",
    "onca": "almofada grande (~9–11 cm), 4 dedos sem garras — felino grande.",
    "cachorro": "4 dedos COM marcas de garras à frente e almofada triangular — diferença clássica para felinos.",
    "gato": "4 dedos sem garras, almofada com lóbulos; pegada pequena e redonda.",
    "capivara": "4 dedos na frente e 3 atrás, membranas entre eles; trilha perto da água.",
    "anta": "3 dedos com cascos arredondados, pegada grande (~10 cm) em trilhas de mata.",
    "veado": "2 cascos pontudos em forma de coração alongado.",
    "quati": "5 dedos longos, palmas bem marcadas; trilha em zigue-zague fuçando o chão.",
    "garça": "3 dedos longos para a frente e 1 para trás, na lama da margem.",
    "lobo-guará": "semelhante à do cachorro, mas maior e com dedos mais juntos e alongados.",
}


def periodo_do_dia(horario: str) -> str:
    try:
        hora = int(str(horario).split(":")[0])
    except (ValueError, IndexError):
        raise ValueError(f"horario inválido: {horario!r} (use HH:MM)")
    if not 0 <= hora <= 23:
        raise ValueError(f"hora fora de 0–23: {horario!r}")
    if hora < 5:
        return "madrugada"
    if hora < 11:
        return "manhã"
    if hora < 17:
        return "tarde"
    if hora < 20:
        return "entardecer"
    return "noite"


def avalia_etica(obs: dict) -> tuple[bool, str]:
    grupo = str(obs.get("grupo", "")).strip().lower()
    minima = DISTANCIA_MINIMA.get(grupo)
    distancia = obs.get("distancia_m")
    if minima is None:
        return True, "grupo sem distância tabelada — use bom senso e binóculo"
    if distancia is None:
        return True, f"distância não anotada; para {grupo}, mantenha ≥ {minima} m"
    if float(distancia) >= minima:
        return True, f"distância respeitosa (≥ {minima} m para {grupo})"
    return False, f"perto demais: {distancia} m < {minima} m recomendados para {grupo} — recue e use zoom/binóculo"


def analisa(entrada: dict) -> dict:
    obs = entrada.get("observacoes") if isinstance(entrada, dict) else None
    if not obs:
        raise ValueError("informe observacoes[] com pelo menos uma observação")
    linhas = []
    for i, o in enumerate(obs):
        if not o.get("especie"):
            raise ValueError(f"observacoes[{i}]: especie é obrigatória")
        if float(o.get("duracao_min", 0)) <= 0:
            raise ValueError(f"observacoes[{i}]: duracao_min deve ser > 0")
        ok, nota = avalia_etica(o)
        comp = str(o.get("comportamento", "")).strip().lower()
        linhas.append({
            "especie": o["especie"],
            "grupo": o.get("grupo", "—"),
            "horario": o.get("horario", "—"),
            "periodo": periodo_do_dia(o.get("horario", "12:00")),
            "comportamento": comp or "—",
            "leitura_comportamento": COMPORTAMENTOS.get(comp, "anote contexto: o que fazia antes e depois?"),
            "duracao_min": float(o["duracao_min"]),
            "distancia_m": o.get("distancia_m"),
            "etica_ok": ok,
            "nota_etica": nota,
        })
    especies = Counter(l["especie"] for l in linhas)
    total = len(linhas)
    # Índice de Shannon: diversidade da sessão (maior = mais variada).
    shannon = -sum((c / total) * math.log(c / total) for c in especies.values())
    periodos = Counter(l["periodo"] for l in linhas)
    comportamentos = Counter(l["comportamento"] for l in linhas)
    alertas = [f"{l['especie']} ({l['horario']}): {l['nota_etica']}" for l in linhas if not l["etica_ok"]]
    if any(l["comportamento"] == "alerta" for l in linhas):
        alertas.append("Houve comportamento de alerta: sinal de que o animal percebeu você — aumente a distância na próxima.")
    dicas = [
        "Nunca alimente animais silvestres: muda o comportamento e pode adoecê-los.",
        "Binóculo e zoom valem mais que aproximação — distância é respeito.",
        "Anote horário, clima e comportamento: padrão só aparece com registro.",
        "Filhote sozinho raramente está abandonado; a mãe costuma estar por perto.",
    ]
    return {
        "observacoes": total,
        "especies": len(especies),
        "tempo_total_min": round(sum(l["duracao_min"] for l in linhas), 1),
        "diversidade_shannon": round(shannon, 3),
        "especie_mais_vista": especies.most_common(1)[0][0],
        "por_periodo": dict(sorted(periodos.items())),
        "por_comportamento": dict(sorted(comportamentos.items())),
        "linhas": linhas,
        "alertas": alertas or ["nenhum alerta de ética — observação respeitosa"],
        "dicas": dicas,
    }


def dados_demo() -> dict:
    """Sessão fictícia fixa (referência 2026-12-16, entardecer/noite)."""
    return {"observacoes": [
        {"especie": "coruja-buraqueira", "grupo": "ave", "horario": "18:40", "comportamento": "alerta", "distancia_m": 30, "duracao_min": 12},
        {"especie": "capivara", "grupo": "mamífero", "horario": "18:55", "comportamento": "alimentação", "distancia_m": 60, "duracao_min": 20},
        {"especie": "quero-quero", "grupo": "ave", "horario": "19:10", "comportamento": "vocalização", "distancia_m": 40, "duracao_min": 8},
        {"especie": "sapo-cururu", "grupo": "anfíbio", "horario": "19:35", "comportamento": "vocalização", "distancia_m": 6, "duracao_min": 15},
        {"especie": "morcego frugívoro", "grupo": "mamífero", "horario": "19:50", "comportamento": "deslocamento", "distancia_m": 20, "duracao_min": 5},
        {"especie": "capivara", "grupo": "mamífero", "horario": "20:05", "comportamento": "cuidado parental", "distancia_m": 80, "duracao_min": 18},
        {"especie": "vaga-lume", "grupo": "inseto", "horario": "20:20", "comportamento": "corte", "distancia_m": 3, "duracao_min": 10},
    ]}


def texto_resumo(r: dict) -> str:
    s = (f"Sessão: {r['observacoes']} observações · {r['especies']} espécies · "
         f"{r['tempo_total_min']} min de campo · diversidade (Shannon) {r['diversidade_shannon']}\n")
    s += f"Espécie mais vista: {r['especie_mais_vista']}\n"
    s += "Por período: " + ", ".join(f"{k} {v}" for k, v in r["por_periodo"].items()) + "\n"
    s += "Comportamentos: " + ", ".join(f"{k} {v}" for k, v in r["por_comportamento"].items()) + "\n"
    s += "Alertas de ética:\n" + "".join(f"  - {a}\n" for a in r["alertas"])
    s += "Dicas de observação respeitosa:\n" + "".join(f"  - {d}\n" for d in r["dicas"])
    return s


def texto_demo() -> str:
    r = analisa(dados_demo())
    return ("Demonstração determinística (dados fictícios, referência 2026-12-16)\n"
            "ARA 190 · Animais & Natureza — caderno de observação do entardecer à noite\n"
            + texto_resumo(r))


def grafico_svg() -> str:
    r = analisa(dados_demo())
    itens = sorted(r["por_comportamento"].items(), key=lambda kv: (-kv[1], kv[0]))
    maximo = max(v for _, v in itens)
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 420" role="img" aria-label="Comportamentos observados na demonstração">',
         '<rect width="880" height="420" fill="#04141a"/>',
         '<text x="40" y="46" font-family="sans-serif" font-size="24" font-weight="700" fill="#e8fbff">ARA 190 · o que os animais estavam fazendo</text>',
         f'<text x="40" y="74" font-family="sans-serif" font-size="15" fill="#8fc7cf">sessão fictícia do entardecer · {r["especies"]} espécies · diversidade Shannon {r["diversidade_shannon"]}</text>']
    for i, (nome, valor) in enumerate(itens):
        y = 104 + i * 48
        larg = int(valor / maximo * 420)
        s.append(f'<text x="40" y="{y + 20}" font-family="sans-serif" font-size="15" fill="#d7f4f7">{nome}</text>')
        s.append(f'<rect x="300" y="{y}" width="{larg}" height="26" rx="13" fill="#14b8a6"/>')
        s.append(f'<text x="{312 + larg}" y="{y + 19}" font-family="sans-serif" font-size="15" font-weight="700" fill="#e8fbff">{valor}</text>')
    s.append("</svg>")
    return "\n".join(s) + "\n"
