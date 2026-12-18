<p align="center"><img src="assets/demo.gif" alt="ARA 2074 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2074 logo" width="120"></p>

# ARA 2074 — Ambient Computing Planner

**Interfaces invisíveis, sensores e consentimento — planejados cômodo a cômodo, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2074/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 2074 planeja uma casa de computação ambiente antes de instalar qualquer coisa: pontua o risco de privacidade por sensor e por cômodo a partir do tipo de sensor, consentimento, retenção e processamento na nuvem ou no aparelho, e recomenda o que remover, pedir consentimento, manter local ou reter por menos tempo.

- Planta dos cômodos com pontos ambientes pulsantes (âmbar)
- Modelo de risco transparente: sensibilidade × consentimento + retenção + nuvem
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 2074](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara2074 demo
./bin/ara2074 plan exemplo/plano.json
./bin/ara2074 grafico assets/grafico.svg
./bin/ara2074 serve   # http://127.0.0.1:20740
make check
```

## Demo determinística

```text
ARA 2074 — Ambient Computing Planner (demo, 2026-12-18)
- Presence radar     Living   presence    consent=granted  risk=21.7 (low)
- Air quality        Living   air         consent=granted  risk=9.8 (low)
- Kitchen camera     Kitchen  camera      consent=pending  risk=84.2 (critical)
- Mic array          Bedroom  microphone  consent=refused  risk=100.0 (critical)
- Temp + humidity    Bedroom  temperature consent=granted  risk=6.7 (low)
- Light sensor       Hall     light       consent=granted  risk=4.1 (low)
- Noise meter        Hall     noise       consent=pending  risk=35.6 (medium)
7 sensors · overall risk 37.4 (medium) · consent 57.1% · local 71.4%
  ! ask_consent: Kitchen camera
  ! keep_local: Kitchen camera
  ! remove_refused: Mic array
  ! keep_local: Mic array
  ! shorten_retention: Mic array
  ! ask_consent: Noise meter
```

## Entrada de exemplo

[`exemplo/plano.json`](exemplo/plano.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2074","porta":20740}` |
| GET | `/api/demo` | deterministic demo (JSON) |
| POST | `/api/plan` | main computation (JSON in/out) |

## Testes

```bash
make check
```

UI trilíngue (EN padrão / PT / ES, preferência salva) e READMEs são cobertos por testes, incluindo conjuntos de chaves i18n iguais.

## Privacidade

Local-first: escuta só em `127.0.0.1`, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão, zero dependências. Seus dados nunca saem da sua máquina.

## Limites honestos

Apenas ajuda de planejamento: as pontuações são uma heurística transparente, não auditoria de privacidade, aconselhamento jurídico nem substituto de ler políticas dos aparelhos e a lei local de privacidade (ex.: LGPD/GDPR). Não controla aparelhos reais.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
