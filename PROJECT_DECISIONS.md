# Radar Sim — Project Decisions

Last updated: 2026-06-11

## Product Goal

Desktop radar simulation where the user can:

1. Spawn scene objects (targets with position, velocity, RCS)
2. Place and configure a radar module (FMCW parameters, antenna geometry)
3. Transmit a chirp, receive the echo, run range-Doppler processing
4. Detect peaks (FFT → CFAR or simple threshold) and estimate **range** and **radial velocity**

MVP radar model: long-range FMCW with separate TX/RX horn antennas.

## Tech Stack

| Layer | Choice | Notes |
|-------|--------|-------|
| UI shell | **PyQt6 + QML** | Python backend exposes models/controllers to QML |
| Signal processing | **NumPy** (CPU fallback) | Default path for tests and CPU-only dev |
| GPU acceleration | **CuPy** (optional `[gpu]` extra) | FFT, beamforming, batch chirp processing |
| Packaging | **setuptools**, `src/` layout | Entry point: `radar-sim` → `radar_sim.main:main` |
| Tests | **pytest** | Unit tests for DSP; no GUI in CI by default |

Install GPU extras only when CUDA is available:

```bash
pip install -e ".[dev,gpu]"
```

## Architecture Principles

- **Separation of concerns**: scene/simulation, radar hardware model, DSP pipeline, and UI are separate modules.
- **GPU when it helps**: use CuPy for large FFT batches; always provide a NumPy fallback with identical API.
- **QML for visuals**: 3D/scene view, object placement, radar placement, parameter panels live in QML; logic stays in Python.
- **Deterministic simulation**: same seed + parameters → same range-Doppler frame (for tests and debugging).
- **Minimal scope**: implement the smallest working slice before adding clutter, multipath, or advanced CFAR.

## Planned Module Layout

```
src/radar_sim/
  main.py              # app entry, QQmlApplicationEngine bootstrap
  ui/                  # QML files + Qt resource registration
  scene/               # objects, transforms, spawn/placement
  radar/               # module config, chirp gen, TX/RX chain
  dsp/                 # FFT, peak find, range/velocity estimation
  backend/             # array backend abstraction (numpy / cupy)
```

## Style & Conventions

- Python 3.10+, type hints on public APIs
- `snake_case` functions/variables, `PascalCase` Qt/QML types
- Dataclasses or small immutable config objects for radar parameters
- No business logic in QML — only bindings, visuals, and user input
- Prefer explicit units in names (`range_m`, `velocity_m_s`, `freq_hz`)

## Implementation Roadmap

- [ ] **Phase 0** — tooling: venv, Cursor rules, package skeleton
- [ ] **Phase 1** — minimal app window (PyQt6 + empty QML scene)
- [ ] **Phase 2** — scene: spawn/move objects, place radar module
- [ ] **Phase 3** — radar model: FMCW chirp TX, echo RX for point targets
- [ ] **Phase 4** — DSP: range FFT, Doppler FFT, peak detection
- [ ] **Phase 5** — UI feedback: overlay detections, range/velocity readout
- [ ] **Phase 6** — GPU path: CuPy backend for FFT hot path
- [ ] **Phase 7** — polish: presets, export frame, parameter validation

## Out of Scope (for now)

- Real-time hardware I/O
- Full electromagnetic scattering models
- Multi-radar networking
- Web or mobile clients
