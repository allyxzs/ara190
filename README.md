# ARA 190 · Animais & Natureza

![Demonstração do ARA 190](assets/demo.gif)

<p align="center"><img src="assets/logo.svg" width="96" alt="Logo do ARA 190"></p>

> **Observar sem perturbar: o caderno de campo que ensina distância e comportamento.**

**Comportamento animal e observação respeitosa**: registre a sessão (espécie, grupo, horário, comportamento, distância, duração) e o ARA 190 resume diversidade, períodos do dia e comportamentos — e avisa quando você chegou perto demais para aquele grupo animal.

Local e privado por desenho: roda só na sua máquina, em `127.0.0.1:1900`, sem rede externa, sem CDN, sem telemetria e sem dependências além da biblioteca padrão. Nenhum dado sai do seu computador.

## O que ele faz

- Ética por grupo: distância mínima recomendada (mamífero ≥ 50 m, ave ≥ 25 m, anfíbio ≥ 5 m…).
- Leitura de comportamentos: alimentação, vocalização, cuidado parental, alerta, corte e mais.
- Diversidade da sessão pelo índice de Shannon, espécie mais vista e tempo total de campo.
- Guia rápido de pegadas (`pegada onça-pintada`, `pegada capivara`…) para ler o chão da trilha.
- Dicas de campo: nunca alimentar silvestres, filhote sozinho, binóculo em vez de aproximação.
- Interface de caderno de observação noturna, acento turquesa, lua e trilha de pegadas.

## Demonstração (saída real, determinística e offline)

A demo usa dados fictícios fixos e data de referência fixa (2026-12-16), então a saída é sempre a mesma:

```text
Demonstração determinística (dados fictícios, referência 2026-12-16)
ARA 190 · Animais & Natureza — caderno de observação do entardecer à noite
Sessão: 7 observações · 6 espécies · 88.0 min de campo · diversidade (Shannon) 1.748
Espécie mais vista: capivara
Por período: entardecer 5, noite 2
Comportamentos: alerta 1, alimentação 1, corte 1, cuidado parental 1, deslocamento 1, vocalização 2
Alertas de ética:
  - morcego frugívoro (19:50): perto demais: 20 m < 50 m recomendados para mamífero — recue e use zoom/binóculo
  - Houve comportamento de alerta: sinal de que o animal percebeu você — aumente a distância na próxima.
Dicas de observação respeitosa:
  - Nunca alimente animais silvestres: muda o comportamento e pode adoecê-los.
  - Binóculo e zoom valem mais que aproximação — distância é respeito.
  - Anote horário, clima e comportamento: padrão só aparece com registro.
  - Filhote sozinho raramente está abandonado; a mãe costuma estar por perto.
```

## A interface

![Print da interface do ARA 190](assets/print.png)

## Gráfico

Gerado pelo próprio código (comando `grafico`), byte a byte determinístico — o `make check` confere com `diff`:

![Gráfico do ARA 190](assets/grafico.svg)

## Como rodar

```sh
./bin/ara190 demo
./bin/ara190 analisar exemplo/observacoes.json
./bin/ara190 pegada onça-pintada
./bin/ara190 serve
```

Depois abra <http://127.0.0.1:1900> no navegador. Para parar, `Ctrl+C`.

## API JSON (só localhost)

- `GET /api/health` → `{"ok":true,"agente":"ara190","porta":1900}`
- `GET /api/demo` → entrada fictícia + resumo
- `POST /api/analisar` → corpo como `exemplo/observacoes.json`, devolve o resumo

## Testes

```sh
make check
```

Testes Python (`unittest`) cobrem períodos do dia, ética de distância, demo/diversidade, validações, pegadas, determinismo e o servidor (health, página, demo, POST válido/inválido).

## Privacidade

- Servidor preso a `127.0.0.1:1900` — não escuta na rede local nem na internet.
- Zero dependências externas, zero chamadas de rede, zero telemetria.
- Os dados que você digita ficam na memória do processo e somem ao fechar.

> **Ressalva honesta:** distâncias mínimas são orientações gerais de observação responsável; regras de parques e o comportamento de cada espécie variam — na dúvida, afaste-se mais. Animal ferido ou em risco: acione a polícia ambiental/órgão local, não tente resgatar por conta própria.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
