import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from animais_natureza.core import (  # noqa: E402
    PEGADAS, analisa, avalia_etica, dados_demo, grafico_svg, periodo_do_dia, texto_demo,
)
from animais_natureza.server import cria_servidor  # noqa: E402


class TestNucleo(unittest.TestCase):
    def test_periodos(self):
        self.assertEqual(periodo_do_dia("03:00"), "madrugada")
        self.assertEqual(periodo_do_dia("08:30"), "manhã")
        self.assertEqual(periodo_do_dia("14:00"), "tarde")
        self.assertEqual(periodo_do_dia("18:40"), "entardecer")
        self.assertEqual(periodo_do_dia("21:00"), "noite")
        with self.assertRaises(ValueError):
            periodo_do_dia("25:00")

    def test_etica_distancia(self):
        ok, _ = avalia_etica({"grupo": "mamífero", "distancia_m": 80})
        self.assertTrue(ok)
        ok, nota = avalia_etica({"grupo": "mamífero", "distancia_m": 10})
        self.assertFalse(ok)
        self.assertIn("perto demais", nota)

    def test_demo(self):
        r = analisa(dados_demo())
        self.assertEqual(r["observacoes"], 7)
        self.assertEqual(r["especies"], 6)
        self.assertEqual(r["especie_mais_vista"], "capivara")
        self.assertGreater(r["diversidade_shannon"], 1.5)
        self.assertTrue(any("alerta" in a for a in r["alertas"]))

    def test_erros(self):
        with self.assertRaises(ValueError):
            analisa({})
        with self.assertRaises(ValueError):
            analisa({"observacoes": [{"grupo": "ave", "duracao_min": 5}]})
        with self.assertRaises(ValueError):
            analisa({"observacoes": [{"especie": "x", "duracao_min": 0}]})

    def test_pegadas_e_determinismo(self):
        self.assertIn("onça-pintada", PEGADAS)
        self.assertEqual(texto_demo(), texto_demo())
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = cria_servidor(0)
        cls.porta = cls.servidor.server_address[1]
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()

    def _get(self, caminho):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{caminho}", timeout=5) as r:
            return r.status, r.read().decode("utf-8")

    def test_health(self):
        status, corpo = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(corpo), {"ok": True, "agente": "ara190", "porta": 1900})

    def test_pagina_e_demo(self):
        _, html = self._get("/")
        self.assertIn("Animais &amp; Natureza", html)
        _, corpo = self._get("/api/demo")
        self.assertEqual(json.loads(corpo)["resumo"]["especies"], 6)

    def test_post_analisar(self):
        dados = json.dumps({"observacoes": [
            {"especie": "garça-branca", "grupo": "ave", "horario": "07:00",
             "comportamento": "alimentação", "distancia_m": 40, "duracao_min": 10}]}).encode()
        req = urllib.request.Request(f"http://127.0.0.1:{self.porta}/api/analisar",
                                     data=dados, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as r:
            self.assertEqual(json.loads(r.read())["especies"], 1)
        req = urllib.request.Request(f"http://127.0.0.1:{self.porta}/api/analisar",
                                     data=b"{quebrado", headers={"Content-Type": "application/json"})
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(req, timeout=5)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
