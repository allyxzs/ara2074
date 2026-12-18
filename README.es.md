<p align="center"><img src="assets/demo.gif" alt="ARA 2074 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 2074 logo" width="120"></p>

# ARA 2074 — Ambient Computing Planner

**Interfaces invisibles, sensores y consentimiento — planificados habitación por habitación, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara2074/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 2074 planifica un hogar de computación ambiental antes de instalar nada: puntúa el riesgo de privacidad por sensor y habitación según el tipo de sensor, consentimiento, retención y procesamiento en la nube o en el dispositivo, y recomienda qué retirar, pedir consentimiento, mantener local o retener menos tiempo.

- Plano de habitaciones con puntos ambientales pulsantes (ámbar)
- Modelo de riesgo transparente: sensibilidad × consentimiento + retención + nube
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista offline

## Interfaz

![ARA 2074](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara2074 demo
./bin/ara2074 plan exemplo/plano.json
./bin/ara2074 grafico assets/grafico.svg
./bin/ara2074 serve   # http://127.0.0.1:20740
make check
```

## Demo determinista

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

## Entrada de ejemplo

[`exemplo/plano.json`](exemplo/plano.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara2074","porta":20740}` |
| GET | `/api/demo` | deterministic demo (JSON) |
| POST | `/api/plan` | main computation (JSON in/out) |

## Pruebas

```bash
make check
```

La UI trilingüe (EN por defecto / PT / ES, preferencia guardada) y los READMEs están cubiertos por pruebas, incluidos conjuntos de claves i18n iguales.

## Privacidad

Local-first: escucha solo en `127.0.0.1`, sin red externa, sin CDN, sin telemetría, solo biblioteca estándar, cero dependencias. Tus datos nunca salen de tu máquina.

## Límites honestos

Solo ayuda de planificación: las puntuaciones son una heurística transparente, no una auditoría de privacidad, asesoría legal ni sustituto de leer políticas de dispositivos y la ley local de privacidad (p. ej. LGPD/GDPR). No controla dispositivos reales.

## Licencia

MIT — ver [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
