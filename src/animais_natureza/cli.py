"""CLI do ARA 190."""
import json
import sys

from .core import PEGADAS, VERSAO, analisa, grafico_svg, texto_demo, texto_resumo
from .server import serve

USO = """ARA 190 · Animais & Natureza {v}
Uso:
  ara190 demo                              sessão fictícia determinística
  ara190 analisar exemplo/observacoes.json resume uma sessão (JSON)
  ara190 pegada onça-pintada               guia rápido de pegadas
  ara190 grafico assets/grafico.svg        gera o gráfico SVG
  ara190 serve                             http://127.0.0.1:1900
  ara190 --version"""


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(USO.format(v=VERSAO))
        return 0
    comando, resto = args[0], args[1:]
    try:
        if comando in ("--version", "versao"):
            print(f"ara190 {VERSAO}")
        elif comando == "demo":
            sys.stdout.write(texto_demo())
        elif comando == "analisar":
            if not resto:
                print("informe o arquivo JSON", file=sys.stderr)
                return 2
            with open(resto[0], encoding="utf-8") as f:
                entrada = json.load(f)
            print("ARA 190 · Animais & Natureza")
            sys.stdout.write(texto_resumo(analisa(entrada)))
        elif comando == "pegada":
            if not resto:
                print("Pegadas no guia: " + ", ".join(sorted(PEGADAS)))
                return 0
            nome = " ".join(resto).strip().lower()
            if nome not in PEGADAS:
                print(f"pegada não encontrada; guia tem: {', '.join(sorted(PEGADAS))}", file=sys.stderr)
                return 1
            print(f"{nome}: {PEGADAS[nome]}")
        elif comando == "grafico":
            destino = resto[0] if resto else "assets/grafico.svg"
            with open(destino, "w", encoding="utf-8", newline="\n") as f:
                f.write(grafico_svg())
            print(f"gráfico escrito em {destino}")
        elif comando == "serve":
            serve()
        else:
            print(USO.format(v=VERSAO), file=sys.stderr)
            return 2
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0
