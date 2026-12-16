# ARA 190 — Animais & Natureza (Python, só stdlib)
.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara190 demo

grafico:
	./bin/ara190 grafico assets/grafico.svg

serve:
	./bin/ara190 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara190 grafico /tmp/ara190-grafico-check.svg
	diff assets/grafico.svg /tmp/ara190-grafico-check.svg
	./bin/ara190 demo > /dev/null
	./bin/ara190 analisar exemplo/observacoes.json > /dev/null
	./bin/ara190 pegada capivara > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
