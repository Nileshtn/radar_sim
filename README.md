# Radar Sim

A desktop radar simulator built with Python, PyQt/QML, and CUDA-oriented signal processing.

The MVP simulates a long-range FMCW radar with separate horn transmit and receive antennas, then estimates object range and radial velocity from a synthetic range-Doppler frame.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev,gpu]"
radar-sim
```

If CUDA/CuPy is not available, install without the `gpu` extra:

```bash
python -m pip install -e ".[dev]"
```

The processing layer automatically falls back to NumPy for tests and CPU-only development.

## Project Memory

Read `PROJECT_DECISIONS.md` before changing the architecture. It records the current product direction, layout, and implementation principles.
