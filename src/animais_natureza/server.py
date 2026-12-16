"""Servidor HTTP só em 127.0.0.1:1900 (stdlib)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import PORTA, analisa, dados_demo
from .web import PAGINA


def _json(handler, status, corpo):
    dados = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(dados)))
    handler.end_headers()
    handler.wfile.write(dados)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # silêncio no terminal
        pass

    def do_GET(self):
        if self.path == "/":
            dados = PAGINA.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(dados)))
            self.end_headers()
            self.wfile.write(dados)
        elif self.path == "/api/health":
            _json(self, 200, {"ok": True, "agente": "ara190", "porta": PORTA})
        elif self.path == "/api/demo":
            _json(self, 200, {"entrada": dados_demo(), "resumo": analisa(dados_demo())})
        else:
            _json(self, 404, {"erro": "rota não encontrada"})

    def do_POST(self):
        if self.path != "/api/analisar":
            _json(self, 404, {"erro": "rota não encontrada"})
            return
        try:
            tamanho = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
            entrada = json.loads(self.rfile.read(tamanho) or b"{}")
            _json(self, 200, analisa(entrada))
        except Exception as exc:  # JSON inválido ou validação
            _json(self, 400, {"erro": str(exc)})


def cria_servidor(porta=PORTA):
    return ThreadingHTTPServer(("127.0.0.1", porta), Handler)


def serve():
    print(f"ARA 190 · Animais & Natureza em http://127.0.0.1:{PORTA} (Ctrl+C para parar)")
    cria_servidor().serve_forever()
