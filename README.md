# pm-inventory

Business-agnostic inventory capability package for ProjectMaker.

## Scope

- Inventory reservation, release, and commit primitives
- Atomic stock adjustments
- Configurable strictness through settings/envs

## Install

```bash
pip install git+https://github.com/unknowncoder05/pm-inventory.git
```

## Design Notes

- No assumptions about product vertical
- Designed to be called from service-layer adapters
- Behavior may be tuned via Django settings/envs
