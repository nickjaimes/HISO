# HISO – Hybrid Intelligent System Optimization (v0.1)

**Author:** Nicolas E. Santiago (Safeway Guardian)  
**Co‑pilot:** ChatGPT (GPT‑5 Thinking)  
**License:** MIT  
**Date:** 2025-11-03

HISO is a closed‑loop meta‑optimizer that orchestrates multiple AI models, rule engines, and heuristics to maximize a multi‑objective score under resource and safety constraints.

## Quickstart

```bash
# 1) (Optional) Create venv
python3 -m venv .venv && source .venv/bin/activate

# 2) Install (nothing extra required for demo)
pip install -U pip

# 3) Run demo loop (prints metrics + objective J)
python -m hiso.ui.cli run --k 3 --iterations 10 --profile edge_mac2015
```

## Layout
```
hiso/
  core/            # controller, safety, scoring, sandbox
  adapters/        # trinity/eagle/sg_hims mock adapters + actuators
  optimizers/      # bandit + dummy optimizers
  ui/              # CLI + dashboard placeholder
  data/            # yaml configs
```

See `canvas` document for the full v1.0 spec. This repo is a minimal runnable stub to ship quickly.

## Roadmap
- v0.1: Demo loop + bandit selector + configs ✅  
- v0.2: Bayesian Optimization, Pareto view, hot‑reload  
- v0.3: Evolutionary multi‑objective, distributed trials  
- v1.0: Audited governance, SG‑CODE CLI skin

## Index

The contents of this repository, in reading order:

1. `pyproject.toml`
2. `hiso/__init__.py`
3. `hiso/core/`
   - `controller.py`
   - `safety.py`
   - `sandbox.py`
   - `scoring.py`
4. `hiso/optimizers/`
   - `bandit.py`
5. `hiso/adapters/`
   - `actuators.py`
   - `eagle.py`
   - `sg_hims.py`
   - `trinity.py`
6. `hiso/ui/`
   - `cli.py`
7. `hiso/data/`
   - `constraints.yaml`
   - `policies.yaml`
   - `weights.yaml`
