# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
uv sync --extra dev            # install deps (numpy, scipy) + pytest/pytest-cov/ruff
uv run pytest                  # run the suite (-q is set in pyproject)
uv run pytest --cov            # with coverage; fails under 90%
uv run pytest tests/test_metrics.py::test_convention_stability_frozen_vs_wandering   # single test
uv run ruff check              # lint (line length 100; rules E,F,I,W,UP,B)
uv run ruff check --fix
```

## Architecture

A four-module library (`src/emcomkit/`) for referential (Lewis) signaling games, where a
sender and receiver invent a shared code from scratch. It provides the *substrate and the
scoring*, not the agents or a training loop — callers bring their own learners and feed
this library their logged results.

The layering is one-directional: `channels.py` and `referents.py` are independent leaf
modules; `metrics.py` imports both; `transcript.py` imports neither (pure formatters).

- **`channels.py` — `SymbolChannel(vocab_size V, message_length L)`**: the invented symbol
  channel. Messages are `L` integers drawn from `0..V-1`. Supplies `bandwidth` (`V**L`) and
  `message_distance` (Hamming) — the message-side input to topographic similarity.
- **`referents.py` — `SignalingEnv(mode=...)`**: the referent space, in two modes that
  determine what can be measured. `flat` gives `K` unstructured one-hot referents, so
  `referent_distance` collapses to 0/1 and compositionality is not measurable. `grid` builds
  an attribute × value table (`K = num_values ** num_attributes`) via `itertools.product`,
  giving referents a real Hamming distance over attributes — the semantic side of
  topographic similarity. Referent index `i` maps deterministically to `attributes_for(i)`
  and `features_for(i)`.
- **`metrics.py`**: pure functions over a run's logged eval events. `convention_stability`
  and `transmission_fidelity` consume `list[dict]` events with the loosely-typed keys
  `mapping` / `step` / `accuracy` (see `tests/test_metrics.py` for the shape).
  `topographic_similarity` takes a `mapping` (referent index → message) plus the env and
  channel.
- **`transcript.py`**: renders a `mapping` + `guesses` into a convention snapshot table
  (flagging referents that collide on the same message) or per-trial exchange lines.

`__init__.py` re-exports the whole public API and pins `__version__` (kept in sync with
`pyproject.toml` by hand).

## Invariants to preserve

These are the library's stated discipline (see `CONTRIBUTING.md`); changes that break them
defeat its purpose.

- **No natural language in the channel or referents.** Symbols render as `s0`, `s1`, … The
  clean-room guarantee is that no inherited meaning can be smuggled in, so any structure in
  an emergent code was invented by the agents.
- **Metrics are threshold-free.** No pass/fail logic, no tuned constants. Acceptance
  criteria belong in a caller's pre-registration, not here.
- **Not-applicable over a spurious number.** When a setup cannot support a metric —
  topographic similarity off a `grid` env or with `message_length == 1`,
  `transmission_fidelity` with no turnover — return `{"applicable": False}` rather than a
  meaningless value. `convention_stability` returns `nan` with fewer than two snapshots.
  Follow this pattern for any new metric.
- **Minimal dependencies.** NumPy and SciPy only in the core; keep it that way.
- **Additive, backward-compatible API changes.** Existing signatures are stable.
- **SPDX header on every source file:**
  ```python
  # SPDX-License-Identifier: Apache-2.0
  # Copyright (c) 2026 emcomkit contributors
  ```

Apache-2.0, extracted from [Beetle-Box](https://github.com/beetle-box) — keep the `NOTICE`
attribution intact.
